from __future__ import annotations

from datetime import date, datetime

import msgspec

from .hazard_kind import HazardKind
from .hazard_zone import HazardZone


class HazardBulletin(msgspec.Struct, frozen=True):
    """What SENAMHI says of one hazard for one day. Without zones, it says there is none."""

    kind: HazardKind
    forecast_day: int
    valid_on: date
    signature: str
    collected_at: datetime
    zones: list[HazardZone]

    def edition(self) -> str:
        """Tells this bulletin from the others about the same day. The nearest sorts first."""
        return f"{self.forecast_day}_{self.collected_at:%Y%m%dT%H%M%S}"
