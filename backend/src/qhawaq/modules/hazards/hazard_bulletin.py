from __future__ import annotations

from datetime import date

import msgspec

from .hazard_kind import HazardKind
from .hazard_zone import HazardZone


class HazardBulletin(msgspec.Struct, frozen=True):
    """What SENAMHI says of one hazard for one day. Without zones, it says there is none."""

    kind: HazardKind
    forecast_day: int
    valid_on: date
    signature: str
    zones: list[HazardZone]
