from __future__ import annotations

from datetime import UTC, datetime

import httpx2

from qhawaq.modules.earthquakes.igp_source import IgpSource
from qhawaq.modules.earthquakes.models import EarthquakeModel
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.earthquakes.revision_window import RevisionWindow
from qhawaq.modules.earthquakes.usgs_source import UsgsSource

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase


class SeismicAgencies:
    OCCURRED_AT = datetime(2026, 12, 30, 7, 24, 36, tzinfo=UTC)
    MILLISECONDS = int(OCCURRED_AT.timestamp() * 1000)

    def __init__(self) -> None:
        self.magnitude = 4.1

    def answer(self, request: httpx2.Request) -> httpx2.Response:
        if "igp" in request.url.host:
            return httpx2.Response(200, json={"features": [{"attributes": self.igp_attributes()}]})
        return httpx2.Response(200, json={"features": [self.usgs_feature()]})

    def igp_attributes(self) -> dict[str, object]:
        return {
            "code": "2026-0899",
            "fechaevento": self.MILLISECONDS,
            "lat": -12.5,
            "lon": -77.1,
            "prof": 40,
            "magnitud": self.magnitude,
            "ref": "30 km al SO de Lurín",
            "int_": None,
        }

    def usgs_feature(self) -> dict[str, object]:
        return {
            "id": "us7000abcd",
            "properties": {"time": self.MILLISECONDS, "mag": self.magnitude, "place": None},
            "geometry": {"type": "Point", "coordinates": [-77.1, -12.5, None]},
        }


class TestEarthquakes:
    async def test_a_revised_earthquake_is_updated_and_not_repeated(self) -> None:
        agencies = SeismicAgencies()
        server = AgencyServer(agencies.answer)
        async with MigratedDatabase():
            earthquakes = EarthquakeRepository()
            window = RevisionWindow(earthquakes)
            for source in (
                IgpSource(server.downloader(), earthquakes, window),
                UsgsSource(server.downloader(), earthquakes, window),
            ):
                agencies.magnitude = 4.1
                await source.collect()
                agencies.magnitude = 4.4
                collection = await source.collect()

                assert collection.data_time == SeismicAgencies.OCCURRED_AT
                stored = await EarthquakeModel.get(agency=source.agency)
                assert (stored.magnitude, stored.occurred_at) == (4.4, SeismicAgencies.OCCURRED_AT)

            assert "2026-12-23 07:24:36" in server.requests[1].url.params["where"]
