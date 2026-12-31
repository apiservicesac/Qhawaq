from __future__ import annotations

from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any, ClassVar

import h3
import httpx2
import msgspec
from shapely import Point

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.forecast.constants import PAST_DAY_HOURS
from qhawaq.modules.forecast.gfs_service import GfsService
from qhawaq.modules.hazards.bulletin_archive import BulletinArchive
from qhawaq.modules.hazards.cell_level_archive import CellLevelArchive
from qhawaq.modules.hazards.hazard_coverage import HazardCoverage
from qhawaq.modules.hazards.models import HazardBulletinModel
from qhawaq.modules.hazards.past_warning_source import PastWarningSource
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.observations.models import AirportObservationModel
from qhawaq.modules.observations.past_airport_source import PastAirportSource
from qhawaq.modules.observations.repository import ObservationRepository
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.places.territory_cell import TerritoryCell
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.past_source import PastSource
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.summaries.cell_history import CellHistory
from qhawaq.modules.summaries.daily_summary import DailySummary
from qhawaq.modules.summaries.past_collector import PastCollector
from qhawaq.modules.summaries.past_weather_source import PastWeatherSource
from qhawaq.shared.period import Period

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase
from .test_forecast import GfsArchive


class PastWarnings:
    """Number 3 is unused, and number 500 of the year before ends on the 1st of January."""

    PERIODS: ClassVar = {
        "qry:500_1_2025": ("2025-12-31T05:00:00Z", "2026-01-02T04:59:59Z"),
        "qry:499_1_2025": ("2025-12-20T05:00:00Z", "2025-12-21T04:59:59Z"),
        "qry:1_1_2026": ("2026-01-02T15:00:00Z", "2026-01-03T04:59:59Z"),
        "qry:1_2_2026": ("2026-01-03T05:00:00Z", "2026-01-04T04:59:59Z"),
        "qry:3_1_2026": ("2026-01-04T05:00:00Z", "2026-01-05T04:59:59Z"),
    }

    def answer(self, request: httpx2.Request) -> httpx2.Response:
        period = self.PERIODS.get(request.url.params["viewparams"])
        return httpx2.Response(
            200, content=msgspec.json.encode({"features": [self.feature(*period)] if period else []})
        )

    def feature(self, starts: str, ends: str) -> dict[str, object]:
        corners = [[-77, -12], [-76, -12], [-76, -11], [-77, -12]]
        return {
            "properties": {"nivel": "Nivel 3", "fecha_emi": "2026-01-01Z", "fech_ini": starts, "fech_fin": ends},
            "geometry": {"type": "Polygon", "coordinates": [corners]},
        }


class PendingCoverage(HazardCoverage):
    """Another bulletin arrives while the first one is measured."""

    def __init__(self) -> None:
        self.pending = ["past", "today"]
        self.measured: list[object] = []

    async def newest_pending(self) -> list[dict[str, Any]]:
        return [{"id": name} for name in self.pending[-1:]]

    async def measure(self, identifier: object) -> None:
        self.pending.remove(str(identifier))
        if not self.measured:
            self.pending.append("just arrived")
        self.measured.append(identifier)


class FailedSource(PastSource):
    name = "failed"

    async def collect(self, period: Period) -> int:
        raise ValueError("nothing")


class TestPastDays:
    def test_a_period_is_split_without_losing_days(self) -> None:
        period = Period(date(2026, 1, 1), date(2026, 3, 5))
        parts = period.parts(31)
        assert [day for part in parts for day in part.days()] == period.days()
        assert parts[-1] == Period(date(2026, 3, 4), date(2026, 3, 5))

    async def test_a_new_bulletin_is_measured_before_the_past_ones(self) -> None:
        coverage = PendingCoverage()
        await coverage.measure_pending()
        assert coverage.measured == ["today", "just arrived", "past"]

    async def test_each_day_gets_the_warnings_that_were_in_force(self, tmp_path: Path) -> None:
        server = AgencyServer(PastWarnings().answer)
        parsing = ParsingProcess()
        source = PastWarningSource(
            SenamhiMapService(server.downloader()),
            parsing,
            HazardRepository(),
            BulletinArchive(TableArchive(ArchiveStorage(tmp_path))),
        )
        async with MigratedDatabase():
            period = Period(date(2026, 1, 1), date(2026, 1, 5))
            assert await source.collect(period) == 4
            asked = len(server.requests)
            assert await source.collect(period) == 0
            stored = await HazardBulletinModel.all().order_by("valid_on").prefetch_related("zones")
        await parsing.stop()

        assert len(server.requests) == asked
        assert [(bulletin.valid_on.day, len(bulletin.zones)) for bulletin in stored] == [
            (1, 1),
            (2, 1),
            (3, 1),
            (4, 1),
            (5, 0),
        ]

    async def test_past_reports_do_not_touch_the_stored_ones(self) -> None:
        rows = [
            "station,valid,lon,lat,elevation,tmpc,sknt,drct,metar",
            "SPJC,2026-01-01 05:00,,,,21.00,6.00,180.00,SPJC 010500Z 18006KT",
            "SPJC,2026-01-01 06:00,,,,,,,SPJC 010600Z",
            "SPXX,2026-01-01 06:00,,,,20.00,,,SPXX 010600Z",
        ]
        server = AgencyServer(lambda _: httpx2.Response(200, text="\n".join(rows)))
        async with MigratedDatabase():
            await AirportObservationModel.create(
                airport="SPJC",
                airport_name="Lima",
                observed_at=datetime(2026, 1, 1, 6, tzinfo=UTC),
                location=Point(-77.1, -12.0),
                altitude_meters=13,
                report="the first one",
            )
            source = PastAirportSource(server.downloader(), ObservationRepository())
            await source.collect(Period(date(2026, 1, 1), date(2026, 1, 1)))
            stored = await AirportObservationModel.all().order_by("observed_at")

        assert server.requests[0].url.params["sts"] == "2026-01-01T05:00Z"
        assert server.requests[0].url.params["ets"] == "2026-01-02T05:00Z"
        assert [(row.temperature_celsius, row.wind_knots, row.wind_direction_degrees) for row in stored] == [
            (21, 6, 180),
            (None, None, None),
        ]
        assert stored[1].report == "the first one"

    async def test_the_weather_of_a_past_day_enters_its_history(self, tmp_path: Path) -> None:
        server = AgencyServer(GfsArchive().answer)
        parsing = ParsingProcess()
        storage = ArchiveStorage(tmp_path)
        archive, cells = TableArchive(storage), CellRepository()
        forecasts = CellForecastArchive(archive)
        summary = DailySummary(archive, cells, forecasts, CellLevelArchive(archive), EarthquakeRepository())
        weather = PastWeatherSource(GfsService(server.downloader(), parsing, PAST_DAY_HOURS), forecasts, cells, summary)
        cell = h3.latlng_to_cell(-13.5, -72, 5)
        async with MigratedDatabase():
            await cells.replace([TerritoryCell(cell, 3000)])
            period = Period(date(2026, 3, 14), date(2026, 3, 15))
            await PastCollector([FailedSource(), weather]).collect(period)
            history = CellHistory(storage)
            assert await history.weather_days() == period.days()
            assert [row["precipitation_millimeters"] for row in await history.read(cell, period)] == [72, 72]
        await parsing.stop()
