from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import date

import pyarrow

from qhawaq.modules.archive.table_archive import TableArchive

from .hazard_bulletin import HazardBulletin
from .hazard_kind import HazardKind


class CellLevelArchive:
    """The level each bulletin gives to every H3 cell."""

    def __init__(self, archive: TableArchive) -> None:
        self.archive = archive

    def file_of(self, bulletin: HazardBulletin) -> str:
        return f"hazard_cells/kind={bulletin.kind}/day={bulletin.valid_on}/{bulletin.edition()}.parquet"

    def holds(self, bulletin: HazardBulletin) -> bool:
        return self.archive.holds(self.file_of(bulletin))

    async def save(self, bulletin: HazardBulletin, cells: Sequence[str], levels: Sequence[int]) -> None:
        table = pyarrow.table({"cell": pyarrow.array(cells), "level": pyarrow.array(levels, pyarrow.int16())})
        await self.archive.save(self.file_of(bulletin), table)

    async def levels(self, kind: HazardKind, day: date) -> Mapping[str, int] | None:
        """From the bulletin nearest to the day and, of its editions, the last one."""
        editions = self.archive.names(f"hazard_cells/kind={kind}/day={day}/*.parquet")
        if not editions:
            return None
        nearest = editions[0].rsplit("_", 1)[0]
        chosen = max(edition for edition in editions if edition.startswith(f"{nearest}_"))
        table = await self.archive.read(chosen)
        return dict(zip(table["cell"].to_pylist(), table["level"].to_pylist(), strict=True))
