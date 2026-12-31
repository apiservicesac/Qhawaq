from __future__ import annotations

from datetime import date, datetime

import msgspec

from .hazard_kind import HazardKind


class PointHazard(msgspec.Struct, frozen=True):
    """What the bulletin of a day says of a point. Level 0 is that it gives it none; the level
    is empty when the agency worded it in a way not seen before."""

    kind: HazardKind
    valid_on: date
    collected_at: datetime
    level: int | None
    label: str
    description: str
    advice: str
