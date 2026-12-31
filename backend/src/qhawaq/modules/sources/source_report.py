from __future__ import annotations

from datetime import datetime
from typing import Self

import msgspec

from .constants import INTERVALS_UNTIL_LATE
from .source import Source
from .source_history import SourceHistory
from .source_state import SourceState


class SourceReport(msgspec.Struct, frozen=True):
    """A source as anyone may check it."""

    name: str
    title: str
    agency: str
    url: str
    interval_seconds: int
    state: SourceState
    history: SourceHistory

    @classmethod
    def of(cls, source: Source, history: SourceHistory, now: datetime) -> Self:
        return cls(
            name=source.name,
            title=source.title,
            agency=source.agency,
            url=source.url,
            interval_seconds=int(source.interval.total_seconds()),
            state=cls.state_of(source, history, now),
            history=history,
        )

    @classmethod
    def state_of(cls, source: Source, history: SourceHistory, now: datetime) -> SourceState:
        if history.consecutive_failures:
            return SourceState.FAILING
        if history.last_success_at is None:
            return SourceState.WAITING
        if now - history.last_success_at > source.interval * INTERVALS_UNTIL_LATE:
            return SourceState.LATE
        return SourceState.CURRENT
