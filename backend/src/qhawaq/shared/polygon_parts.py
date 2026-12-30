from __future__ import annotations

from shapely import Geometry, GeometryCollection, MultiPolygon, Polygon, make_valid


class PolygonParts:
    """The valid polygons a shape is made of. Repairing one can leave loose lines or points,
    which hold no area and are dropped."""

    @classmethod
    def of(cls, shape: Geometry) -> list[Polygon]:
        match shape:
            case Polygon() if shape.is_valid:
                return [shape]
            case Polygon():
                return cls.of(make_valid(shape))
            case MultiPolygon() | GeometryCollection():
                return [polygon for part in shape.geoms for polygon in cls.of(part)]
            case _:
                return []
