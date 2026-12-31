from __future__ import annotations

from datetime import date, datetime, time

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
