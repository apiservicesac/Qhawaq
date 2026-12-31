from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import httpx2

from qhawaq.modules.satellite.eonet_source import EonetSource
from qhawaq.modules.satellite.event_search import EventSearch
from qhawaq.modules.satellite.repository import NaturalEventRepository

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase


class TestEonetSource:
    ANSWER: ClassVar[dict[str, object]] = {
        "events": [
            {
                "id": "EONET_1",
                "title": "Flood in Peru",
                "link": "https://eonet.gsfc.nasa.gov/api/v3/events/EONET_1",
                "closed": "2026-12-17T00:00:00Z",
                "categories": [{"id": "floods", "title": "Floods"}],
                "sources": [{"id": "GDACS", "url": "https://www.gdacs.org/report"}],
                "geometry": [
                    {"date": "2026-12-14T00:00:00Z", "type": "Point", "coordinates": [-75.5, -14.5]},
                    {
                        "date": "2026-12-15T20:00:00Z",
                        "type": "Polygon",
                        "coordinates": [[[-75, -14], [-74, -14], [-74, -13], [-75, -13], [-75, -14]]],
                    },
                ],
            }
        ]
    }

    async def test_an_event_keeps_its_first_moment_and_its_last_area(self) -> None:
        server = AgencyServer(lambda request: httpx2.Response(200, json=self.ANSWER))
        source = EonetSource(server.downloader(), NaturalEventRepository())
        async with MigratedDatabase():
            await source.collect()
            assert (await source.collect()).records == 1
            during = await EventSearch().between(datetime(2026, 12, 16, tzinfo=UTC), datetime(2026, 12, 17, tzinfo=UTC))
            after = await EventSearch().between(datetime(2026, 12, 20, tzinfo=UTC), datetime(2026, 12, 21, tzinfo=UTC))

        assert [request.url.params["days"] for request in server.requests] == ["366", "60"]
        assert after == []
        (event,) = during
        assert event.started_at == datetime(2026, 12, 14, tzinfo=UTC)
        assert event.url == "https://www.gdacs.org/report"
        assert -75 < event.longitude < -74
