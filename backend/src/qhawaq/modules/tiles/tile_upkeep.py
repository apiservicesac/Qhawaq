from __future__ import annotations

import asyncio

from shapely import unary_union

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.boundary_source import BoundarySource
from qhawaq.modules.places.constants import TERRAIN_ZOOM
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.sources.repository import CollectionRunRepository

from .tile_grid import TileGrid
from .tile_set import TileSet


class TileUpkeep:
    """Builds the files of tiles again when the boundaries have been collected since."""

    def __init__(
        self,
        storage: ArchiveStorage,
        runs: CollectionRunRepository,
        places: PlaceRepository,
        *kinds: TileSet,
    ) -> None:
        self.storage = storage
        self.runs = runs
        self.places = places
        self.kinds = kinds

    async def build_missing(self) -> None:
        collected_at = (await self.runs.history(BoundarySource.name)).last_success_at
        if collected_at is None:
            return
        outdated = [kind for kind in self.kinds if self.written_at(kind.file) < collected_at.timestamp()]
        if not outdated:
            return
        country = unary_union(list(await self.places.department_areas()))
        tiles = await asyncio.to_thread(TileGrid.covering, country, TERRAIN_ZOOM)
        for kind in outdated:
            await kind.build(tiles)

    def written_at(self, name: str) -> float:
        return self.storage.path(name).stat().st_mtime if self.storage.holds(name) else 0
