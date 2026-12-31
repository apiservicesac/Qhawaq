from __future__ import annotations

import asyncio
from datetime import date

from pyarrow import compute, parquet

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.shared.period import Period

from .constants import WEATHER_COLUMNS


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

    async def weather_days(self) -> list[date]:
        return await asyncio.to_thread(lambda: [day for day in self.days() if self.has_weather(day)])

    def has_weather(self, day: date) -> bool:
        """Looks only at the summary of the file. A day the forecast began late in is written empty."""
        metadata = parquet.ParquetFile(self.storage.path(self.file_of(day))).metadata
        column = metadata.schema.to_arrow_schema().get_field_index(WEATHER_COLUMNS[0])
        return column >= 0 and any(
            metadata.row_group(group).column(column).statistics.null_count < metadata.row_group(group).num_rows
            for group in range(metadata.num_row_groups)
        )

    @staticmethod
    def file_of(day: date) -> str:
        return f"cells/day={day}/cells.parquet"
