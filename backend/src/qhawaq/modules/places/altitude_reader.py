from __future__ import annotations

from collections.abc import Mapping

import numpy
from rasterio.errors import RasterioIOError
from rasterio.io import MemoryFile
from shapely import Point

from qhawaq.modules.sources.errors import SourceDataError

from .terrain_tile import TerrainTile


class AltitudeReader:
    """Terrarium tiles write the altitude in their colors: red * 256 + green + blue / 256 - 32768."""

    SEA_LEVEL = 32768

    def read(self, content: bytes, tile: TerrainTile, points: Mapping[str, Point]) -> dict[str, float]:
        try:
            with MemoryFile(content) as file, file.open() as image:
                red, green, blue = image.read(indexes=[1, 2, 3]).astype(numpy.float64)
        except RasterioIOError as error:
            raise SourceDataError(f"{tile} is not an image") from error
        altitudes = red * 256 + green + blue / 256 - self.SEA_LEVEL
        return {code: self.altitude_at(altitudes, tile, point) for code, point in points.items()}

    def altitude_at(self, altitudes: numpy.ndarray, tile: TerrainTile, point: Point) -> float:
        column, row = tile.pixel(point, altitudes.shape[0])
        return round(float(altitudes[row, column]), 1)
