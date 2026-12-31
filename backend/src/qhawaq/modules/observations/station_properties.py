from __future__ import annotations

import msgspec

from .constants import STATION_COLUMNS


class StationProperties(msgspec.Struct, frozen=True, rename=STATION_COLUMNS):
    code: str
    name: str
    latitude: float
    longitude: float
    category: str | None = None
    altitude: float | None = None
    department: str | None = None
    province: str | None = None
    district: str | None = None
