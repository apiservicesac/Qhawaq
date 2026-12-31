from __future__ import annotations

from collections.abc import Sequence

import h3
from shapely.geometry import mapping
from shapely.geometry.base import BaseGeometry

from .constants import SAMPLE_RESOLUTION


class TerritoryReader:
    @staticmethod
    def samples(areas: Sequence[BaseGeometry]) -> list[str]:
        """The small cells whose center lies on the territory."""
        return sorted({cell for area in areas for cell in h3.geo_to_cells(mapping(area), SAMPLE_RESOLUTION)})
