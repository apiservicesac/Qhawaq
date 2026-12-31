from __future__ import annotations

from datetime import datetime

import msgspec
from shapely import Point


class NaturalEvent(msgspec.Struct, frozen=True):
    """Something seen from space or reported to NASA, at one point of the area it covers."""

    code: str
    title: str
    category: str
    url: str
    started_at: datetime
    closed_at: datetime | None
    location: Point
