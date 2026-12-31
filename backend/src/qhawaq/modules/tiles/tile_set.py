from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from qhawaq.modules.places.terrain_tile import TerrainTile


class TileSet(Protocol):
    """One of the files of tiles, which knows how to build itself."""

    file: str

    async def build(self, tiles: Sequence[TerrainTile]) -> None: ...
