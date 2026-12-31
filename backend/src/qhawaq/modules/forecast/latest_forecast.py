from __future__ import annotations

import asyncio

from .forecast_run import ForecastRun
from .forecast_store import ForecastStore


class LatestForecast:
    """The last run, kept in memory until another one arrives. Whoever asks while it is being
    read waits for that same reading."""

    def __init__(self, store: ForecastStore) -> None:
        self.store = store
        self.run: ForecastRun | None = None
        self.reading = asyncio.Lock()

    async def get(self) -> ForecastRun | None:
        async with self.reading:
            issued_at = self.store.latest()
            if issued_at is not None and (self.run is None or self.run.issued_at != issued_at):
                self.run = await self.store.read(issued_at)
            return self.run
