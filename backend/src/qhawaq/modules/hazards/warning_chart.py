from __future__ import annotations

from datetime import date, datetime, timedelta

import msgspec

from qhawaq.shared.constants import PERU_ZONE
from qhawaq.shared.peru_time import PeruTime


class WarningChart(msgspec.Struct, frozen=True):
    """One of the maps of a numbered weather warning, and when its zones start and end. Two
    warnings months apart can share a number, and then the map has the zones of both."""

    number: int
    position: int
    year: int
    signature: str
    periods: frozenset[tuple[datetime, datetime]]

    def view(self) -> str:
        """How SENAMHI is asked for it."""
        return f"qry:{self.number}_{self.position}_{self.year}"

    def is_in_force(self, day: date) -> bool:
        start, end = PeruTime.range_of(day)
        return any(starts_at < end and ends_at > start for starts_at, ends_at in self.periods)

    def last_day(self) -> date:
        """One that ends at midnight does not reach the day that begins."""
        last_moment = max(ends_at for _, ends_at in self.periods) - timedelta(microseconds=1)
        return last_moment.astimezone(PERU_ZONE).date()
