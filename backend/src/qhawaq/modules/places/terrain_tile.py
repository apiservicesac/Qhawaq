from __future__ import annotations

from math import asinh, atan, degrees, floor, pi, radians, sinh, tan
from typing import Self

import msgspec
from shapely import Point


class TerrainTile(msgspec.Struct, frozen=True):
    """A square of the web map grid."""

    zoom: int
    column: int
    row: int

    @staticmethod
    def position(point: Point, zoom: int) -> tuple[float, float]:
        tiles_per_side = 2**zoom
        column = (point.x + 180) / 360 * tiles_per_side
        row = (1 - asinh(tan(radians(point.y))) / pi) / 2 * tiles_per_side
        return column, row

    @classmethod
    def holding(cls, point: Point, zoom: int) -> Self:
        column, row = cls.position(point, zoom)
        return cls(zoom, floor(column), floor(row))

    def pixel(self, point: Point, pixels_per_side: int) -> tuple[int, int]:
        column, row = self.position(point, self.zoom)
        return floor((column - self.column) * pixels_per_side), floor((row - self.row) * pixels_per_side)

    def bounds(self) -> tuple[float, float, float, float]:
        """West, south, east and north, in degrees."""
        tiles_per_side = 2**self.zoom
        west, east = (column / tiles_per_side * 360 - 180 for column in (self.column, self.column + 1))
        north, south = (degrees(atan(sinh(pi * (1 - 2 * row / tiles_per_side)))) for row in (self.row, self.row + 1))
        return west, south, east, north
