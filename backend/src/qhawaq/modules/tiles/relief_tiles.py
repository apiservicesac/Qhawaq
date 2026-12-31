from __future__ import annotations

import asyncio

from pmtiles.tile import Compression, TileType
from shapely import box
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.constants import TERRAIN_ZOOM
from qhawaq.modules.places.terrain_service import TerrainService
from qhawaq.modules.places.terrain_tile import TerrainTile

from .constants import (
    NEIGHBORS_BAND_DEGREES,
    RELIEF_BOUNDS,
    RELIEF_FILE,
    SIMULTANEOUS_TILES,
    SURROUNDINGS_ZOOM,
)
from .tile_grid import TileGrid
from .tile_package import TilePackage


class ReliefTiles:
    """Altitudes for the map to draw the relief: images whose colors tell the meters."""

    file = RELIEF_FILE

    def __init__(self, storage: ArchiveStorage, terrain: TerrainService) -> None:
        self.storage = storage
        self.terrain = terrain
        self.package = TilePackage(
            "Relief of Peru",
            TileType.PNG,
            Compression.NONE,
            {"attribution": "Terrain Tiles", "encoding": "terrarium"},
        )

    async def build(self, country: BaseGeometry) -> None:
        tiles = await asyncio.to_thread(self.tiles, country)
        turns = asyncio.Semaphore(SIMULTANEOUS_TILES)
        async with asyncio.TaskGroup() as group:
            readings = {tile: group.create_task(self.read(tile, turns)) for tile in tiles}
        contents = {tile: reading.result() for tile, reading in readings.items()}
        await asyncio.to_thread(
            self.storage.save, self.file, lambda location: self.package.write(location, contents, RELIEF_BOUNDS)
        )

    @staticmethod
    def tiles(country: BaseGeometry) -> list[TerrainTile]:
        """In 3D the relief is seen far beyond the border, so the neighbors have it too, with less detail far away."""
        surroundings = TileGrid.covering(box(*RELIEF_BOUNDS), SURROUNDINGS_ZOOM)
        near = TileGrid.covering(country.buffer(NEIGHBORS_BAND_DEGREES), TERRAIN_ZOOM)
        return list(dict.fromkeys([*surroundings, *near]))

    async def read(self, tile: TerrainTile, turns: asyncio.Semaphore) -> bytes:
        async with turns:
            return await self.terrain.content(tile)
