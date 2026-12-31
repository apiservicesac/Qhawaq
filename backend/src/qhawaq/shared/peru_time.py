from __future__ import annotations

from collections.abc import Iterable
from datetime import date, datetime, time, timedelta

from qhawaq.shared.constants import PERU_ZONE


class PeruTime:
    @staticmethod
    def today() -> date:
        return datetime.now(PERU_ZONE).date()

    @staticmethod
    def start_of(day: date) -> datetime:
        return datetime.combine(day, time.min, PERU_ZONE)

    @staticmethod
    def read(text: str) -> datetime:
        """A moment without its own zone is taken as Peru's."""
        moment = datetime.fromisoformat(text)
        return moment if moment.tzinfo else moment.replace(tzinfo=PERU_ZONE)

    @classmethod
    def range_of(cls, day: date) -> tuple[datetime, datetime]:
        """From the start of the day to the start of the next one."""
        return cls.start_of(day), cls.start_of(day + timedelta(days=1))

    @staticmethod
    def days_of(moments: Iterable[datetime]) -> list[date]:
        return sorted({moment.astimezone(PERU_ZONE).date() for moment in moments})
