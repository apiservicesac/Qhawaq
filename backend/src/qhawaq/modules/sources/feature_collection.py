from __future__ import annotations

import msgspec
from shapely import from_geojson
from shapely.geometry.base import BaseGeometry

from .constants import ABSENT_GEOMETRY


class Feature[Properties](msgspec.Struct, frozen=True):
    properties: Properties
    geometry: msgspec.Raw = msgspec.Raw(ABSENT_GEOMETRY)

    def shape(self) -> BaseGeometry | None:
        content = bytes(self.geometry)
        return None if content == ABSENT_GEOMETRY else from_geojson(content)


class FeatureCollection[Properties](msgspec.Struct, frozen=True):
    features: list[Feature[Properties]]
