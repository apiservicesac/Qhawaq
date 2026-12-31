from __future__ import annotations

from collections.abc import Sequence

from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .bulletin_archive import BulletinArchive
from .cell_level_archive import CellLevelArchive
from .cell_level_reader import CellLevelReader
from .hazard_bulletin import HazardBulletin
from .repository import HazardRepository


class BulletinUpkeep:
    """Completes the archive of each stored bulletin and leaves only the ones in force in the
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
        in_force = await self.hazards.in_force()
        for identifier in await self.hazards.identifiers():
            bulletin = await self.hazards.read(identifier)
            if not self.is_archived(bulletin):
                await self.complete(bulletin, cells)
            elif identifier not in in_force:
                await self.hazards.delete(identifier)

    def is_archived(self, bulletin: HazardBulletin) -> bool:
        return self.bulletins.holds(bulletin) and self.levels.holds(bulletin)

    async def complete(self, bulletin: HazardBulletin, cells: Sequence[str]) -> None:
        if not self.bulletins.holds(bulletin):
            await self.bulletins.save(bulletin)
        if not self.levels.holds(bulletin):
            levels = await self.parsing.run(CellLevelReader.read, bulletin, cells)
            await self.levels.save(bulletin, cells, levels)
