from __future__ import annotations

from collections.abc import Sequence
from uuid import UUID

from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .bulletin_archive import BulletinArchive
from .cell_level_archive import CellLevelArchive
from .cell_level_reader import CellLevelReader
from .hazard_bulletin import HazardBulletin
from .repository import HazardRepository


class BulletinUpkeep:
    """Completes the archive of each stored bulletin and leaves only the needed ones in the
    database. A bulletin leaves one visit after its files were written, never in the same one."""

    def __init__(
        self,
        hazards: HazardRepository,
        bulletins: BulletinArchive,
        levels: CellLevelArchive,
        cells: CellRepository,
        parsing: ParsingProcess,
    ) -> None:
        self.hazards = hazards
        self.bulletins = bulletins
        self.levels = levels
        self.cells = cells
        self.parsing = parsing

    async def run(self) -> None:
        cells = [cell.cell for cell in await self.cells.all()]
        if not cells:
            return
        needed = await self.hazards.needed()
        for identifier in await self.hazards.identifiers():
            if not await self.is_archived(identifier):
                await self.complete(await self.hazards.read(identifier), cells)
            elif identifier not in needed:
                await self.hazards.delete(identifier)

    async def is_archived(self, identifier: UUID) -> bool:
        """Without reading the zones, which add up to gigabytes in a year."""
        outline = await self.hazards.outline(identifier)
        return self.levels.holds(outline) and self.bulletins.holds(outline, await self.hazards.count_areas(identifier))

    async def complete(self, bulletin: HazardBulletin, cells: Sequence[str]) -> None:
        if not self.bulletins.holds(bulletin, sum(len(zone.areas) for zone in bulletin.zones)):
            await self.bulletins.save(bulletin)
        if not self.levels.holds(bulletin):
            levels = await self.parsing.run(CellLevelReader.read, bulletin, cells)
            await self.levels.save(bulletin, cells, levels)
