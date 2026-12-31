from __future__ import annotations

import asyncio
from datetime import date, timedelta

from pyarrow import parquet

from qhawaq.modules.archive.archive_storage import ArchiveStorage

from .cell_history import CellHistory
from .constants import WEATHER_COLUMNS, WEEK_DAYS
from .schemas import CountryDayResponse, CountryWeekResponse


class CountryDay:
    """Reads the weather of every cell in one day, or the rain of its week."""

    def __init__(self, storage: ArchiveStorage) -> None:
        self.storage = storage

    async def read(self, day: date) -> CountryDayResponse:
        return await asyncio.to_thread(self.columns, day)

    async def week(self, start: date) -> CountryWeekResponse:
        return await asyncio.to_thread(self.rain, start)

    def rain(self, start: date) -> CountryWeekResponse:
        read = [self.columns(start + timedelta(days=ahead)) for ahead in range(WEEK_DAYS)]
        days = [day for day in read if any(value is not None for value in day.precipitation_millimeters)]
        if not days:
            return CountryWeekResponse(start=start, days=0, cells=[], precipitation_millimeters=[])
        totals: dict[str, float] = {}
        for day in days:
            for cell, millimeters in zip(day.cells, day.precipitation_millimeters, strict=True):
                totals[cell] = totals.get(cell, 0) + (millimeters or 0)
        return CountryWeekResponse(
            start=start,
            days=len(days),
            cells=list(totals),
            precipitation_millimeters=[round(total, 1) for total in totals.values()],
        )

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
