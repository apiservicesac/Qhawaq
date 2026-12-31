from __future__ import annotations

import asyncio
from collections.abc import Sequence

from pmtiles.tile import Compression, TileType

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.terrain_service import TerrainService
from qhawaq.modules.places.terrain_tile import TerrainTile

from .constants import RELIEF_FILE, SIMULTANEOUS_TILES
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

    async def build(self, tiles: Sequence[TerrainTile]) -> None:
        turns = asyncio.Semaphore(SIMULTANEOUS_TILES)
        async with asyncio.TaskGroup() as group:
            readings = {tile: group.create_task(self.read(tile, turns)) for tile in tiles}
        contents = {tile: reading.result() for tile, reading in readings.items()}
        await asyncio.to_thread(self.storage.save, self.file, lambda location: self.package.write(location, contents))

    async def read(self, tile: TerrainTile, turns: asyncio.Semaphore) -> bytes:
        async with turns:
            return await self.terrain.content(tile)
