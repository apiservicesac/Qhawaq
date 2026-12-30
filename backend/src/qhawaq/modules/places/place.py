from __future__ import annotations

import msgspec
from shapely import Point
from shapely.geometry.base import BaseGeometry

from .place_level import PlaceLevel


class Place(msgspec.Struct, frozen=True):
    """`code` is the official ubigeo: two digits per level, so a place's begins with its
    parent's."""

    code: str
    level: PlaceLevel
    name: str
    area: BaseGeometry
    center: Point
    cell: str
