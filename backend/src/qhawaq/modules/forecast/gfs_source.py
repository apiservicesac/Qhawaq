from __future__ import annotations

from datetime import UTC, datetime, timedelta

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.errors import SourceUnavailableError
from qhawaq.modules.sources.source import Source

from .forecast_store import ForecastStore
from .gfs_service import GfsService


class GfsSource(Source):
    """Looks for a new run every half hour. There are four a day."""

    name = "noaa_gfs"
    title = "Pronóstico GFS a 0.25 grados, siete días"
    agency = "NOAA"
    server = "noaa_open_data"
    interval = timedelta(minutes=30)

    def __init__(self, service: GfsService, store: ForecastStore) -> None:
        self.service = service
        self.store = store

    async def collect(self) -> Collection:
        cycle = await self.service.latest_complete_cycle(datetime.now(UTC))
        if cycle is None:
            raise SourceUnavailableError("The GFS has published no complete run in the last day")
        if not self.store.holds(cycle.issued_at):
            await self.store.save(await self.service.read(cycle))
        return Collection(len(self.service.HOURS), cycle.issued_at)
