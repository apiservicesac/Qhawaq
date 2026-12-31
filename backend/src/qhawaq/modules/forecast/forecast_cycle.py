from __future__ import annotations

from datetime import datetime, timedelta
from typing import Self

import msgspec

from .constants import HOURS_BETWEEN_CYCLES


class ForecastCycle(msgspec.Struct, frozen=True):
    """One of the four daily runs of the GFS."""

    issued_at: datetime

    @classmethod
    def recent(cls, moment: datetime, count: int) -> list[Self]:
        """The last cycles started by then, the newest first."""
        hour = moment.hour - moment.hour % HOURS_BETWEEN_CYCLES
        newest = moment.replace(hour=hour, minute=0, second=0, microsecond=0)
        return [cls(newest - timedelta(hours=HOURS_BETWEEN_CYCLES * cycles_back)) for cycles_back in range(count)]
