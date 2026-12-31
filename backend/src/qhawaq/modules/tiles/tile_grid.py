from __future__ import annotations

from shapely import Point, box, intersects, prepare
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.places.terrain_tile import TerrainTile


class TileGrid:
    """The squares of the web map that touch an area."""

    @staticmethod
    def covering(area: BaseGeometry, deepest_zoom: int) -> list[TerrainTile]:
        prepare(area)
        west, south, east, north = area.bounds
        found: list[TerrainTile] = []
        for zoom in range(deepest_zoom + 1):
            first = TerrainTile.holding(Point(west, north), zoom)
            last = TerrainTile.holding(Point(east, south), zoom)
            squares = [
                TerrainTile(zoom, column, row)
                for column in range(first.column, last.column + 1)
                for row in range(first.row, last.row + 1)
            ]
            touching = intersects(area, [box(*square.bounds()) for square in squares])
            found.extend(square for square, touches in zip(squares, touching, strict=True) if touches)
        return found
