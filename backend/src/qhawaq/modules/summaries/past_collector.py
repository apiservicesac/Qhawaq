from __future__ import annotations

from collections.abc import Sequence
import logging

from qhawaq.modules.sources.past_source import PastSource
from qhawaq.shared.period import Period


class PastCollector:
    """Asks every agency for past days. A failure never reaches the others."""

    def __init__(self, sources: Sequence[PastSource]) -> None:
        self.sources = sources
        self.log = logging.getLogger(__name__)

    async def collect(self, period: Period) -> None:
        for source in self.sources:
            self.log.info("%s from %s to %s", source.name, period.start, period.end)
            try:
                records = await source.collect(period)
            except Exception:
                self.log.exception("%s failed", source.name)
            else:
                self.log.info("%s collected, %d records", source.name, records)
