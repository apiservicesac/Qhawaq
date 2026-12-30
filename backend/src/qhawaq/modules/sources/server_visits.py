from __future__ import annotations

from collections.abc import Sequence
from datetime import UTC, datetime

from .repository import CollectionRunRepository
from .source import Source
from .source_collector import SourceCollector
from .visit_schedule import VisitSchedule


class ServerVisits:
    """Visits, one after another, the sources of a server whose turn has come."""

    def __init__(
        self,
        sources: Sequence[Source],
        runs: CollectionRunRepository,
        collector: SourceCollector,
        schedule: VisitSchedule,
    ) -> None:
        self.sources = sources
        self.runs = runs
        self.collector = collector
        self.schedule = schedule

    async def visit_due(self) -> None:
        for source in self.sources:
            history = await self.runs.history(source.name)
            if self.schedule.is_due(source.interval, history, datetime.now(UTC)):
                await self.collector.visit(source)
