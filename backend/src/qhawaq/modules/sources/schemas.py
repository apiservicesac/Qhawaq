from __future__ import annotations

from datetime import datetime
from typing import Self

from dooservice_kernel.http import Response

from .source_report import SourceReport
from .source_state import SourceState


class SourceResponse(Response):
    name: str
    title: str
    agency: str
    url: str
    state: SourceState
    interval_seconds: int
    data_time: datetime | None
    records: int
    last_success_at: datetime | None
    last_attempt_at: datetime | None
    consecutive_failures: int

    @classmethod
    def of(cls, report: SourceReport) -> Self:
        return cls(
            name=report.name,
            title=report.title,
            agency=report.agency,
            url=report.url,
            state=report.state,
            interval_seconds=report.interval_seconds,
            data_time=report.history.data_time,
            records=report.history.records,
            last_success_at=report.history.last_success_at,
            last_attempt_at=report.history.last_attempt_at,
            consecutive_failures=report.history.consecutive_failures,
        )


class CitationResponse(Response):
    """The source of a value, as it goes beside it."""

    name: str
    agency: str
    url: str
    state: SourceState
    last_success_at: datetime | None

    @classmethod
    def of(cls, report: SourceReport) -> Self:
        return cls(
            name=report.name,
            agency=report.agency,
            url=report.url,
            state=report.state,
            last_success_at=report.history.last_success_at,
        )
