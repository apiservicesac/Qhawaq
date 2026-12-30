from __future__ import annotations

from datetime import datetime, timedelta
from typing import ClassVar, Self

import msgspec


class ForecastCycle(msgspec.Struct, frozen=True):
    """One of the four daily runs of the GFS."""

    EVERY_HOURS: ClassVar[int] = 6

    issued_at: datetime

    @classmethod
    def recent(cls, moment: datetime, count: int) -> list[Self]:
        """The last cycles started by then, the newest first."""
        hour = moment.hour - moment.hour % cls.EVERY_HOURS
        newest = moment.replace(hour=hour, minute=0, second=0, microsecond=0)
        return [cls(newest - timedelta(hours=cls.EVERY_HOURS * cycles_back)) for cycles_back in range(count)]
