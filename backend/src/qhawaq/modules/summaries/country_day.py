from __future__ import annotations

import asyncio
from datetime import date

from pyarrow import parquet

from qhawaq.modules.archive.archive_storage import ArchiveStorage

from .cell_history import CellHistory
from .constants import WEATHER_COLUMNS
from .schemas import CountryDayResponse


class CountryDay:
    """Reads the weather of every cell in one day."""

    def __init__(self, storage: ArchiveStorage) -> None:
        self.storage = storage

    async def read(self, day: date) -> CountryDayResponse:
        return await asyncio.to_thread(self.columns, day)

    def columns(self, day: date) -> CountryDayResponse:
        name = CellHistory.file_of(day)
        if not self.storage.holds(name):
            return CountryDayResponse(day=day, cells=[], **{column: [] for column in WEATHER_COLUMNS})
        table = parquet.ParquetFile(self.storage.path(name)).read()
        known = {
            column: [None if value is None else round(value, 1) for value in table[column].to_pylist()]
            for column in WEATHER_COLUMNS
            if column in table.column_names
        }
        missing: list[float | None] = [None] * table.num_rows
        return CountryDayResponse(
            day=day,
            cells=table["cell"].to_pylist(),
            **{column: known.get(column, missing) for column in WEATHER_COLUMNS},
        )
