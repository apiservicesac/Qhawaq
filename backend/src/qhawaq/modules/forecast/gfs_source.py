from __future__ import annotations

from datetime import UTC, datetime, timedelta

from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.errors import SourceUnavailableError
from qhawaq.modules.sources.source import Source

from .cell_forecast_archive import CellForecastArchive
from .forecast_cycle import ForecastCycle
from .forecast_store import ForecastStore
from .gfs_service import GfsService


class GfsSource(Source):
    """Looks for a new run every half hour. There are four a day."""

    name = "noaa_gfs"
    title = "GFS forecast at 0.25 degrees, seven days"
    agency = "NOAA"
    server = "noaa_open_data"
    url = "https://registry.opendata.aws/noaa-gfs-bdp-pds/"
    interval = timedelta(minutes=30)

    def __init__(
        self, service: GfsService, store: ForecastStore, summaries: CellForecastArchive, cells: CellRepository
    ) -> None:
        self.service = service
        self.store = store
        self.summaries = summaries
        self.cells = cells

    async def collect(self) -> Collection:
        cycle = await self.service.latest_complete_cycle(datetime.now(UTC))
        if cycle is None:
            raise SourceUnavailableError("The GFS has published no complete run in the last day")
        if not self.store.holds(cycle.issued_at):
            await self.store.save(await self.service.read(cycle))
        if not self.summaries.holds(cycle.issued_at):
            await self.summarize(cycle)
        return Collection(len(self.service.hours), cycle.issued_at)

    async def summarize(self, cycle: ForecastCycle) -> None:
        cells = await self.cells.all()
        if not cells:
            raise SourceUnavailableError("The cells to summarize the forecast on have not been collected yet")
        await self.summaries.save(await self.store.read(cycle.issued_at), cells)
