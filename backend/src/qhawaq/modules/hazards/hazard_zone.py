from __future__ import annotations

from datetime import datetime

import msgspec
from shapely import Polygon


class HazardZone(msgspec.Struct, frozen=True):
    label: str
    level: int | None
    description: str
    advice: str
    starts_at: datetime | None
    ends_at: datetime | None
    areas: list[Polygon]
