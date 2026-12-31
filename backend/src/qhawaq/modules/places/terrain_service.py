from __future__ import annotations

import asyncio
from collections import defaultdict
from collections.abc import Mapping

from shapely import Point

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .altitude_reader import AltitudeReader
from .constants import SIMULTANEOUS_TILES, TERRAIN_ADDRESS, TERRAIN_ZOOM
from .terrain_tile import TerrainTile


class TerrainService:
    """Altitudes from the open Terrain Tiles."""

    def __init__(self, downloader: Downloader, parsing: ParsingProcess) -> None:
        self.downloader = downloader
        self.parsing = parsing
        self.reader = AltitudeReader()

    async def altitudes(self, points: Mapping[str, Point]) -> dict[str, float]:
        by_tile: defaultdict[TerrainTile, dict[str, Point]] = defaultdict(dict)
        for code, point in points.items():
            by_tile[TerrainTile.holding(point, TERRAIN_ZOOM)][code] = point
        turns = asyncio.Semaphore(SIMULTANEOUS_TILES)
        async with asyncio.TaskGroup() as group:
            readings = [group.create_task(self.read(tile, inside, turns)) for tile, inside in by_tile.items()]
        return {code: altitude for reading in readings for code, altitude in reading.result().items()}

    async def read(self, tile: TerrainTile, points: Mapping[str, Point], turns: asyncio.Semaphore) -> dict[str, float]:
        async with turns:
            content = await self.downloader.read(f"{TERRAIN_ADDRESS}/{tile.zoom}/{tile.column}/{tile.row}.png")
            return await self.parsing.run(self.reader.read, content, tile, points)
