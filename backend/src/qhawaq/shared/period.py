from __future__ import annotations

from datetime import date, timedelta
from typing import Self

import msgspec

from .invalid_period_error import InvalidPeriodError


class Period(msgspec.Struct, frozen=True):
    """From one day to another, both included."""

    start: date
    end: date

    @classmethod
    def of(cls, start: date, end: date, longest: int) -> Self:
        if end < start:
            raise InvalidPeriodError("The period ends before it starts")
        if (end - start).days >= longest:
            raise InvalidPeriodError(f"A period has up to {longest} days", {"limit": longest})
        return cls(start, end)

    def parts(self, longest: int) -> list[Self]:
        """The same days in periods of up to that many."""
        days = self.days()
        return [type(self)(days[first], days[first : first + longest][-1]) for first in range(0, len(days), longest)]

    def days(self) -> list[date]:
        return [self.start + timedelta(days=distance) for distance in range((self.end - self.start).days + 1)]
