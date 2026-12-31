from __future__ import annotations

import asyncio
from datetime import date

from pyarrow import compute, parquet

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.shared.period import Period


class CellHistory:
    """Reads the daily summaries of one cell."""

    def __init__(self, storage: ArchiveStorage) -> None:
        self.storage = storage

    async def read(self, cell: str, period: Period) -> list[dict[str, object]]:
        return await asyncio.to_thread(self.rows, cell, period)

    def rows(self, cell: str, period: Period) -> list[dict[str, object]]:
        found: list[dict[str, object]] = []
        for day in period.days():
            if self.storage.holds(self.file_of(day)):
                table = parquet.ParquetFile(self.storage.path(self.file_of(day))).read()
                inside = table.filter(compute.field("cell") == cell).drop_columns("cell")
                found.extend({"day": day, **row} for row in inside.to_pylist())
        return found

    def first_day(self) -> date | None:
        return next(iter(self.days()), None)

    def days(self) -> list[date]:
        names = self.storage.names("cells/day=*/cells.parquet")
        return [date.fromisoformat(name.split("=")[1].split("/")[0]) for name in names]

    @staticmethod
    def file_of(day: date) -> str:
        return f"cells/day={day}/cells.parquet"
