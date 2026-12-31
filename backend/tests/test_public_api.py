from __future__ import annotations

import csv
from datetime import UTC, datetime, timedelta
from io import BytesIO, StringIO
from pathlib import Path

import pyarrow
from pyarrow import parquet
import pytest
from shapely import Point

from qhawaq.modules.satellite.natural_event import NaturalEvent
from qhawaq.modules.satellite.repository import NaturalEventRepository
from qhawaq.shared.peru_time import PeruTime

from .public_api import PublicApi


class TestPublicApi:
    async def test_a_point_tells_everything_known_with_its_sources(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            answer = await api.get("/place", latitude=-12.05, longitude=-77.03)
            outside = await api.get("/place", latitude=-33.4, longitude=-70.6)

        found = answer.json()
        assert answer.status_code == 200, found
        assert [place["code"] for place in found["places"]] == ["15", "1505"]
        assert (found["altitude_meters"], found["cell"], found["forecast"]) == (100, api.CELL, None)
        hazards = {hazard["kind"]: hazard for hazard in found["hazards"]}
        assert [day["level"] for day in hazards["river_flood"]["days"]] == [3]
        assert hazards["river_flood"]["source"]["url"].startswith("https://")
        assert hazards["gully"]["days"] == []
        assert found["earthquakes"]["count"] == 1
        assert found["earthquakes"]["strongest"]["code"] == "near"
        assert found["earthquakes"]["strongest"]["distance_kilometers"] == pytest.approx(9.4, abs=0.2)
        assert (outside.status_code, outside.json()["code"]) == (404, "outside_peru")

    async def test_layers_and_history_answer_by_zone_and_date(self, tmp_path: Path) -> None:
        today = PeruTime.today()
        async with PublicApi(tmp_path, today) as api:
            floods = await api.get("/hazards/river_flood", place="15")
            elsewhere = await api.get("/hazards/river_flood", box="-72,-14,-71,-13")
            mild = await api.get("/hazards/river_flood", place="15", minimum_level=4)
            strong = await api.get("/earthquakes", minimum_magnitude=6)
            in_lima = await api.get("/earthquakes", place="15")
            history = await api.get("/history", latitude=-12.05, longitude=-77.03)
            places = await api.get("/places", name="canete")
            boundary = await api.get("/places/15/boundary")

        assert [feature["properties"]["level"] for feature in floods.json()["features"]] == [3]
        assert elsewhere.json()["features"] == mild.json()["features"] == []
        assert [earthquake["code"] for earthquake in strong.json()] == ["far"]
        assert [earthquake["code"] for earthquake in in_lima.json()] == ["near"]
        assert [(day["day"], day["gully_level"]) for day in history.json()["days"]] == [(str(today), 3)]
        assert [place["code"] for place in places.json()] == ["1505"]
        assert boundary.json()["features"][0]["geometry"]["type"] == "MultiPolygon"

    async def test_the_map_gets_the_days_and_the_whole_country(self, tmp_path: Path) -> None:
        today = PeruTime.today()
        async with PublicApi(tmp_path, today) as api:
            days = await api.get("/days")
            kept = days.headers["Cache-Control"]
            weather = await api.get(f"/days/{today}")
            empty = await api.get(f"/days/{today - timedelta(days=9)}")
            dry = await api.get(f"/days/{today}/week")
            for ahead in range(2):
                name = f"cells/day={today + timedelta(days=ahead)}/cells.parquet"
                await api.archive.save(
                    name, pyarrow.table({"cell": [api.CELL], "precipitation_millimeters": [4.25 + ahead]})
                )
            warm = pyarrow.table({"cell": [api.CELL], "minimum_temperature_celsius": [18.5]})
            await api.archive.save(f"cells/day={today + timedelta(days=2)}/cells.parquet", warm)
            known = await api.get("/days")
            week = await api.get(f"/days/{today}/week")
            before = await api.get("/forecast/wind")
            await api.save_forecast()
            wind = await api.get("/forecast/wind")
            temperature = await api.get("/forecast/temperature")

        assert kept == "public, max-age=300"
        shown = {layer["layer"]: layer["days"] for layer in days.json()}
        assert shown == {"river_flood": [str(today)], "weather_summary": []}
        assert known.json()[-1]["days"] == [str(today + timedelta(days=2))]
        assert len(weather.json()["cells"]) == 2
        assert weather.json()["precipitation_millimeters"] == [None, None]
        assert empty.json()["cells"] == []
        assert (dry.json()["days"], dry.json()["cells"]) == (0, [])
        assert (week.json()["days"], week.json()["precipitation_millimeters"]) == (2, [9.4])
        assert (before.status_code, before.json()["code"]) == (404, "no_forecast")
        found = temperature.json()
        assert found["source"]["agency"] == "NOAA"
        assert len(found["times"]) == len(found["values"]["celsius"]) == 2
        assert len(found["altitudes_meters"]) == found["rows"] * found["columns"] == len(found["values"]["celsius"][0])
        assert found["values"]["celsius"][0][0] == 20.1
        assert set(wind.json()["values"]) == {"east_meters_per_second", "north_meters_per_second"}

    async def test_a_place_tells_what_happened_each_day(self, tmp_path: Path) -> None:
        today = PeruTime.today()
        async with PublicApi(tmp_path, today) as api:
            await NaturalEventRepository().save(
                [
                    NaturalEvent("near", "Flood in Peru", "floods", "https://nasa", datetime.now(UTC), None, api.LIMA),
                    NaturalEvent("far", "Fire", "wildfires", "https://nasa", datetime.now(UTC), None, Point(-71, -16)),
                ]
            )
            timeline = (await api.get("/place/timeline", latitude=-12.05, longitude=-77.03)).json()
            everywhere = (await api.get("/natural-events")).json()

        days = timeline["days"]
        assert [day["day"] for day in days] == [str(today - timedelta(days=ago)) for ago in range(6, -1, -1)]
        assert all(day["events"] == [] for day in days[:-1])
        events = {event["kind"]: event for event in days[-1]["events"]}
        assert set(events) == {"river_flood", "earthquake", "natural_event"}
        assert events["river_flood"]["level"] == 3
        assert events["river_flood"]["source"]["agency"] == "SENAMHI"
        assert events["earthquake"]["magnitude"] == 4.5
        assert days[-1]["bulletins"] == ["river_flood"]
        assert len(everywhere) == 2

    async def test_the_same_zone_downloads_in_every_format(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            as_csv = await api.get("/downloads/cells", place="15")
            as_geojson = await api.get("/downloads/cells", place="15", format="geojson")
            as_geoparquet = await api.get("/downloads/cells", place="15", format="geoparquet")
            country = await api.get("/downloads/cells")
            drawn = await api.get("/downloads/cells", polygon="-77.5,-12.5;-76.5,-12.5;-77,-11.5")
            floods = await api.get("/downloads/river_floods", format="geoparquet")

        rows = list(csv.DictReader(StringIO(as_csv.text)))
        assert [(row["cell"], row["gully_level"]) for row in rows] == [(api.CELL, "3")]
        assert -12.2 < float(rows[0]["latitude"]) < -11.9
        assert [feature["properties"]["cell"] for feature in as_geojson.json()["features"]] == [api.CELL]
        table = parquet.read_table(BytesIO(as_geoparquet.content))
        assert table["cell"].to_pylist() == [api.CELL]
        assert b"geo" in (table.schema.metadata or {})
        assert len(country.text.splitlines()) == 3
        assert drawn.text == as_csv.text
        assert parquet.read_table(BytesIO(floods.content))["level"].to_pylist() == [3]

    async def test_days_from_before_a_column_existed_still_download(self, tmp_path: Path) -> None:
        today = PeruTime.today()
        yesterday = today - timedelta(days=1)
        async with PublicApi(tmp_path, today) as api:
            await api.archive.save(f"cells/day={yesterday}/cells.parquet", pyarrow.table({"cell": [api.CELL]}))
            answer = await api.get("/downloads/cells", place="15", start=str(yesterday), end=str(today))
        assert [row["gully_level"] for row in csv.DictReader(StringIO(answer.text))] == ["", "3"]

    @pytest.mark.parametrize(
        ("path", "status", "code"),
        [
            ("/places/99", 404, "place_not_found"),
            ("/hazards/gully", 400, "invalid_zone"),
            ("/hazards/gully?box=1,2,3", 400, "invalid_zone"),
            ("/hazards/gully?box=-82,-19,-68,1", 400, "invalid_zone"),
            ("/earthquakes?place=15&box=-72,-14,-71,-13", 400, "invalid_zone"),
            ("/earthquakes?start=2026-12-30&end=2026-12-01", 400, "invalid_period"),
            ("/history?latitude=0&longitude=0", 404, "outside_peru"),
            ("/downloads/cells?polygon=-77,-12;-76,-12", 400, "invalid_zone"),
            ("/downloads/cells?polygon=-77,-12;-76,-11;-77,-11;-76,-12", 400, "invalid_zone"),
            ("/downloads/nope", 404, "unknown_dataset"),
            ("/downloads/gullies?start=2020-01-01&end=2020-01-02", 404, "nothing_to_download"),
            ("/downloads/cells?format=geojson&start=2026-01-01&end=2026-12-01", 400, "invalid_period"),
        ],
    )
    async def test_a_wrong_request_says_what_is_wrong(self, tmp_path: Path, path: str, status: int, code: str) -> None:
        async with PublicApi(tmp_path, PeruTime.today() - timedelta(days=1)) as api:
            answer = await api.get(path)
        assert (answer.status_code, answer.json()["code"]) == (status, code)

    async def test_each_address_has_a_quota(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today(), queries=2, downloads=1) as api:
            queries = [(await api.get("/sources")).status_code for _ in range(3)]
            downloads = [(await api.get("/downloads/cells")).status_code for _ in range(2)]
        assert queries == [200, 200, 429]
        assert downloads == [200, 429]
