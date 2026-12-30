from __future__ import annotations

from datetime import UTC, datetime, timedelta

from .repository import CollectionRunRepository


class RunCleanup:
    def __init__(self, runs: CollectionRunRepository, keep: timedelta) -> None:
        self.runs = runs
        self.keep = keep

    async def forget_old(self) -> None:
        await self.runs.forget_before(datetime.now(UTC) - self.keep)
