from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

import httpx2
import msgspec

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.hazards.bulletin_archive import BulletinArchive
from qhawaq.modules.hazards.models import HazardBulletinModel
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.hazards.warning_collector import WarningCollector
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.shared.peru_time import PeruTime

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase


class NumberedWarnings:
    """Forty warnings that ended, one from yesterday to tomorrow, and a later one that ended. The
    layer without a number is empty, as SENAMHI's was on the last days of 2026."""

    def __init__(self, today: date) -> None:
        self.today = today
        ended = (today - timedelta(days=5),)
        self.days = dict.fromkeys(range(1, 41), ended) | {
            41: (today - timedelta(days=1), today, today + timedelta(days=1)),
            42: ended,
        }

    def answer(self, request: httpx2.Request) -> httpx2.Response:
        day = self.day_of(request.url.params.get("viewparams", ""))
        return httpx2.Response(200, content=msgspec.json.encode({"features": [self.feature(day)] if day else []}))

    def day_of(self, view: str) -> date | None:
        if not view:
            return None
        number, position, year = (int(part) for part in view.removeprefix("qry:").split("_"))
        days = self.days.get(number, ()) if year == self.today.year else ()
        return days[position - 1] if position <= len(days) else None

    def feature(self, day: date) -> dict[str, object]:
        starts, ends = (moment.isoformat() for moment in PeruTime.range_of(day))
        corners = [[-77, -12], [-76, -12], [-76, -11], [-77, -12]]
        return {
            "properties": {"nivel": "Nivel 3", "fecha_emi": day.isoformat(), "fech_ini": starts, "fech_fin": ends},
            "geometry": {"type": "Polygon", "coordinates": [corners]},
        }


class TestCurrentWarnings:
    async def test_they_are_read_by_number_and_followed_until_they_are_withdrawn(self, tmp_path: Path) -> None:
        today = PeruTime.today()
        agency = NumberedWarnings(today)
        server = AgencyServer(agency.answer)
        parsing = ParsingProcess()
        archive = BulletinArchive(TableArchive(ArchiveStorage(tmp_path)))
        collector = WarningCollector(SenamhiMapService(server.downloader()), parsing, HazardRepository(), archive)
        async with MigratedDatabase():
            collection = await collector.collect()
            assert (collection.records, collection.data_time) == (1, PeruTime.start_of(today))
            assert await self.zones_by_distance(today) == {-1: 1, 0: 1, 1: 1}

            before = self.downloads(server)
            await collector.collect()
            assert self.downloads(server) == before

            agency.days[41] = agency.days[41][:1]
            assert (await collector.collect()).records == 0
            assert await self.zones_by_distance(today) == {-1: 1, 0: 0, 1: 0}
        await parsing.stop()

    def downloads(self, server: AgencyServer) -> int:
        """Requests for zones, and not only for dates."""
        return sum("propertyName" not in request.url.params for request in server.requests)

    async def zones_by_distance(self, today: date) -> dict[int, int]:
        bulletins = await HazardBulletinModel.all().prefetch_related("zones")
        return {(bulletin.valid_on - today).days: len(bulletin.zones) for bulletin in bulletins}
