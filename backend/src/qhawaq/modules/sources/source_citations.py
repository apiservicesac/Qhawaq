from __future__ import annotations

from datetime import UTC, datetime

from .repository import CollectionRunRepository
from .source_catalog import SourceCatalog
from .source_report import SourceReport


class SourceCitations:
    """Who a value comes from and how recent it is, to go beside the value."""

    def __init__(self, catalog: SourceCatalog, runs: CollectionRunRepository) -> None:
        self.catalog = catalog
        self.runs = runs

    async def cite(self, *names: str) -> dict[str, SourceReport]:
        now = datetime.now(UTC)
        return {
            source.name: SourceReport.of(source, await self.runs.history(source.name), now)
            for source in self.catalog.all()
            if source.name in names
        }
