from __future__ import annotations

from datetime import date, datetime, time
from zoneinfo import ZoneInfo


class PeruTime:
    ZONE = ZoneInfo("America/Lima")

    @classmethod
    def today(cls) -> date:
        return datetime.now(cls.ZONE).date()

    @classmethod
    def start_of(cls, day: date) -> datetime:
        return datetime.combine(day, time.min, cls.ZONE)

    @classmethod
    def read(cls, text: str) -> datetime:
        """A moment without its own zone is taken as Peru's."""
        moment = datetime.fromisoformat(text)
        return moment if moment.tzinfo else moment.replace(tzinfo=cls.ZONE)
