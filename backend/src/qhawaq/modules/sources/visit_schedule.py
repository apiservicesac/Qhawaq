from __future__ import annotations

from datetime import datetime, timedelta

from .source_history import SourceHistory


class VisitSchedule:
    """When a source is visited again: after its interval, or sooner after a failure, waiting
    twice as long each time and never longer than the interval."""

    FIRST_RETRY = timedelta(minutes=1)
    LONGEST_DOUBLING = 20

    def is_due(self, interval: timedelta, history: SourceHistory, now: datetime) -> bool:
        if history.last_attempt_at is None:
            return True
        return now >= history.last_attempt_at + self.wait(interval, history.consecutive_failures)

    def wait(self, interval: timedelta, consecutive_failures: int) -> timedelta:
        if consecutive_failures == 0:
            return interval
        doublings = min(consecutive_failures - 1, self.LONGEST_DOUBLING)
        return min(self.FIRST_RETRY * 2**doublings, interval)
