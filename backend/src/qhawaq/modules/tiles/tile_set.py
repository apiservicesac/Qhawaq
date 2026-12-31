from __future__ import annotations

from typing import Protocol

from shapely.geometry.base import BaseGeometry


class TileSet(Protocol):
    """One of the files of tiles, which knows how to build itself."""

    file: str

    async def build(self, country: BaseGeometry) -> None: ...
