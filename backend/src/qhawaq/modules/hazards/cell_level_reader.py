from __future__ import annotations

from collections.abc import Sequence

import h3
import numpy
from shapely import Polygon, STRtree

from .hazard_bulletin import HazardBulletin


class CellLevelReader:
    @staticmethod
    def read(bulletin: HazardBulletin, cells: Sequence[str]) -> list[int]:
        """The highest level that touches each cell, and 0 where none does."""
        areas = [area for zone in bulletin.zones for area in zone.areas]
        area_levels = numpy.array([zone.level or 0 for zone in bulletin.zones for area in zone.areas], dtype=int)
        levels = numpy.zeros(len(cells), dtype=int)
        if areas:
            hexagons = [
                Polygon([(longitude, latitude) for latitude, longitude in h3.cell_to_boundary(cell)]) for cell in cells
            ]
            area_positions, cell_positions = STRtree(hexagons).query(areas, predicate="intersects")
            numpy.maximum.at(levels, cell_positions, area_levels[area_positions])
        return levels.tolist()
