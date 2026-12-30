from __future__ import annotations

import asyncio
from datetime import UTC, datetime, timedelta
import logging

from .repository import CollectionRunRepository
from .source import Source


class SourceCollector:
    """Visits one source and records how it went. A failure never reaches the other sources."""

    LONGEST_VISIT = timedelta(minutes=45)

    def __init__(self, runs: CollectionRunRepository) -> None:
        self.runs = runs
        self.log = logging.getLogger(__name__)

    async def visit(self, source: Source) -> None:
        started_at = datetime.now(UTC)
        try:
            async with asyncio.timeout(self.LONGEST_VISIT.total_seconds()):
                collection = await source.collect()
        except Exception as error:
            self.log.warning("%s failed", source.name, exc_info=True)
            await self.runs.record_failure(source.name, started_at, datetime.now(UTC), self.describe(error))
            return
        await self.runs.record_success(
            source.name, started_at, datetime.now(UTC), collection.records, collection.data_time
        )
        self.log.info("%s collected, %d records", source.name, collection.records)

    def describe(self, error: Exception) -> str:
        """Downloads made at once fail as a group, whose own text says nothing of the cause."""
        if isinstance(error, ExceptionGroup):
            return self.describe(error.exceptions[0])
        return f"{type(error).__name__}: {error}"
