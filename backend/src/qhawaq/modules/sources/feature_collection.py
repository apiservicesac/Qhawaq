from __future__ import annotations

from typing import ClassVar

import msgspec
from shapely import from_geojson
from shapely.geometry.base import BaseGeometry


class Feature[Properties](msgspec.Struct, frozen=True):
    ABSENT_GEOMETRY: ClassVar[bytes] = b"null"

    properties: Properties
    geometry: msgspec.Raw = msgspec.Raw(b"null")

    def shape(self) -> BaseGeometry | None:
        content = bytes(self.geometry)
        return None if content == self.ABSENT_GEOMETRY else from_geojson(content)


class FeatureCollection[Properties](msgspec.Struct, frozen=True):
    features: list[Feature[Properties]]
