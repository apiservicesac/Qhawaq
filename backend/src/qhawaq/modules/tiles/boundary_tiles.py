from __future__ import annotations

import asyncio
import gzip

from pmtiles.tile import Compression, TileType
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.constants import TERRAIN_ZOOM
from qhawaq.modules.places.terrain_tile import TerrainTile
from qhawaq.shared.spatial_query import SpatialQuery

from .constants import BOUNDARIES_FILE, BOUNDARY_ZOOMS
from .tile_grid import TileGrid
from .tile_package import TilePackage


class BoundaryTiles:
    """Departments, provinces and districts as vector tiles."""

    file = BOUNDARIES_FILE

    def __init__(self, storage: ArchiveStorage) -> None:
        self.storage = storage
        fields = {"code": "String", "name": "String", "altitude_meters": "Number"}
        layers = [{"id": name, "minzoom": zoom, "fields": fields} for name, zoom in BOUNDARY_ZOOMS.items()]
        self.package = TilePackage(
            "Boundaries of Peru",
            TileType.MVT,
            Compression.GZIP,
            {"attribution": "IGN, OCHA (CC BY-IGO)", "vector_layers": layers},
        )

    async def build(self, country: BaseGeometry) -> None:
        tiles = await asyncio.to_thread(TileGrid.covering, country, TERRAIN_ZOOM)
        contents = {tile: gzip.compress(await self.draw(tile), mtime=0) for tile in tiles}
        await asyncio.to_thread(
            self.storage.save, self.file, lambda location: self.package.write(location, contents, country.bounds)
        )

    async def draw(self, tile: TerrainTile) -> bytes:
        """The layers of a vector tile go one after another."""
        drawn = [await self.draw_layer(name, tile) for name, zoom in BOUNDARY_ZOOMS.items() if tile.zoom >= zoom]
        return b"".join(drawn)

    async def draw_layer(self, name: str, tile: TerrainTile) -> bytes:
        rows = await SpatialQuery.rows(
            f"""
            SELECT ST_AsMVT(feature, '{name}', 4096, 'shape') AS layer FROM (
                SELECT code, name, altitude_meters,
                       ST_AsMVTGeom(ST_Transform(area, 3857), ST_TileEnvelope($1, $2, $3), 4096, 64) AS shape
                FROM published.{name} WHERE area && ST_Transform(ST_TileEnvelope($1, $2, $3), 4326)
            ) AS feature WHERE shape IS NOT NULL
            """,
            tile.zoom,
            tile.column,
            tile.row,
        )
        return rows[0]["layer"]
