from __future__ import annotations

import msgspec

from .constants import USGS_COLUMNS


class UsgsProperties(msgspec.Struct, frozen=True, rename=USGS_COLUMNS):
    occurred_milliseconds: int
    magnitude: float | None
    place: str | None


class UsgsGeometry(msgspec.Struct, frozen=True):
    coordinates: tuple[float, float, float | None]


class UsgsFeature(msgspec.Struct, frozen=True, rename=USGS_COLUMNS):
    code: str
    properties: UsgsProperties
    geometry: UsgsGeometry


class UsgsAnswer(msgspec.Struct, frozen=True):
    features: list[UsgsFeature]
