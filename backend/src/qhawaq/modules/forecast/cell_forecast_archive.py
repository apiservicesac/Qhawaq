from __future__ import annotations

import asyncio
from collections.abc import Sequence
from datetime import date, datetime, timedelta

import pyarrow
from pyarrow import compute

from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.places.territory_cell import TerritoryCell

from .cell_forecast import CellForecast
from .constants import DAYS_COVERED
from .forecast_run import ForecastRun


class CellForecastArchive:
    """The daily summary of every run."""

    def __init__(self, archive: TableArchive) -> None:
        self.archive = archive

    def file_of(self, issued_at: datetime) -> str:
        return f"forecast_cells/model=gfs/issued_on={issued_at:%Y-%m-%d}/{issued_at:%H}.parquet"

    def holds(self, issued_at: datetime) -> bool:
        return self.archive.holds(self.file_of(issued_at))

    async def save(self, run: ForecastRun, cells: Sequence[TerritoryCell]) -> None:
        table = await asyncio.to_thread(CellForecast(run, cells).table)
        await self.archive.save(self.file_of(run.issued_at), table)

    async def of_day(self, day: date) -> pyarrow.Table | None:
        """From the last run that covers the whole day."""
        for days_before in range(DAYS_COVERED + 1):
            issued_on = day - timedelta(days=days_before)
            for name in reversed(self.archive.names(f"forecast_cells/model=gfs/issued_on={issued_on}/*.parquet")):
                rows = (await self.archive.read(name)).filter(compute.field("day") == day)
                if rows.num_rows:
                    return rows
        return None
