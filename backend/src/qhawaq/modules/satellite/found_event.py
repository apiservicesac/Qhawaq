from __future__ import annotations

from datetime import datetime

import msgspec


class FoundEvent(msgspec.Struct, frozen=True):
    code: str
    title: str
    category: str
    url: str
    started_at: datetime
    closed_at: datetime | None
    latitude: float
    longitude: float
    distance_kilometers: float | None = None
