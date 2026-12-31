from __future__ import annotations

import asyncio
from collections import defaultdict
from collections.abc import Mapping

from shapely import Point

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .altitude_reader import AltitudeReader
from .constants import SIMULTANEOUS_TILES, TERRAIN_ADDRESS, TERRAIN_ZOOM
from .terrain_tile import TerrainTile


class TerrainService:
    """Altitudes from the open Terrain Tiles. Each tile is downloaded once and kept."""

    def __init__(self, downloader: Downloader, parsing: ParsingProcess, storage: ArchiveStorage) -> None:
        self.downloader = downloader
        self.parsing = parsing
        self.storage = storage
        self.reader = AltitudeReader()

    async def altitudes(self, points: Mapping[str, Point]) -> dict[str, float]:
        by_tile: defaultdict[TerrainTile, dict[str, Point]] = defaultdict(dict)
        for code, point in points.items():
            by_tile[TerrainTile.holding(point, TERRAIN_ZOOM)][code] = point
        turns = asyncio.Semaphore(SIMULTANEOUS_TILES)
        async with asyncio.TaskGroup() as group:
            readings = [group.create_task(self.read(tile, inside, turns)) for tile, inside in by_tile.items()]
        return {code: altitude for reading in readings for code, altitude in reading.result().items()}

    async def altitude(self, point: Point) -> float:
        tile = TerrainTile.holding(point, TERRAIN_ZOOM)
        content = await self.content(tile)
        return (await asyncio.to_thread(self.reader.read, content, tile, {"point": point}))["point"]

    async def read(self, tile: TerrainTile, points: Mapping[str, Point], turns: asyncio.Semaphore) -> dict[str, float]:
        async with turns:
            return await self.parsing.run(self.reader.read, await self.content(tile), tile, points)

    async def content(self, tile: TerrainTile) -> bytes:
        name = f"terrain/{tile.zoom}/{tile.column}/{tile.row}.png"
        if self.storage.holds(name):
            return await asyncio.to_thread(self.storage.path(name).read_bytes)
        content = await self.downloader.read(f"{TERRAIN_ADDRESS}/{tile.zoom}/{tile.column}/{tile.row}.png")
        self.storage.save(name, lambda location: location.write_bytes(content))
        return content
