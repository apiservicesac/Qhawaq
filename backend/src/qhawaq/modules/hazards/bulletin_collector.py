from __future__ import annotations

from datetime import UTC, datetime

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.shared.peru_time import PeruTime

from .bulletin_archive import BulletinArchive
from .bulletin_reader import BulletinReader
from .constants import FULL_DOWNLOAD_EVERY
from .hazard_coverage import HazardCoverage
from .hazard_layer import HazardLayer
from .models import HazardBulletinModel
from .repository import HazardRepository


class BulletinCollector:
    """Asks first for the levels and dates of a layer, under a kilobyte, and downloads its
    zones only when those changed or a day has passed."""

    def __init__(
        self,
        service: SenamhiMapService,
        parsing: ParsingProcess,
        hazards: HazardRepository,
        archive: BulletinArchive,
        coverage: HazardCoverage,
    ) -> None:
        self.service = service
        self.parsing = parsing
        self.hazards = hazards
        self.archive = archive
        self.coverage = coverage

    async def collect(self, layer: HazardLayer) -> Collection:
        reader = BulletinReader(layer)
        signature = reader.signature(await self.service.read(layer.layer, layer.signature_columns()))
        latest = await self.hazards.latest(layer)
        if latest is not None and self.still_holds(latest, signature):
            return Collection(await self.hazards.count_zones(latest), PeruTime.start_of(latest.valid_on))
        bulletin = await self.parsing.run(reader.read, await self.service.read(layer.layer))
        await self.archive.save(bulletin)
        await self.hazards.save(bulletin)
        await self.coverage.measure_pending()
        return Collection(len(bulletin.zones), PeruTime.start_of(bulletin.valid_on))

    def still_holds(self, latest: HazardBulletinModel, signature: str) -> bool:
        age = datetime.now(UTC) - latest.collected_at
        return latest.signature == signature and age < FULL_DOWNLOAD_EVERY
