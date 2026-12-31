from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

import msgspec
from shapely.geometry.base import BaseGeometry


class HazardZone(msgspec.Struct, frozen=True):
    label: str
    level: int | None
    description: str
    advice: str
    starts_at: datetime | None
    ends_at: datetime | None
    areas: Sequence[BaseGeometry]
