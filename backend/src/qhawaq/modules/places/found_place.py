from __future__ import annotations

import msgspec

from .place_level import PlaceLevel


class FoundPlace(msgspec.Struct, frozen=True):
    code: str
    level: PlaceLevel
    name: str
    altitude_meters: float
    square_kilometers: float
    latitude: float
    longitude: float
    cell: str
