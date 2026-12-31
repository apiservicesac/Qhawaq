from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.config import Config
from dooservice_kernel.periodic import Periodic
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.places.terrain_service import TerrainService
from qhawaq.modules.sources.config import SourcesConfig
from qhawaq.modules.sources.repository import CollectionRunRepository

from .boundary_tiles import BoundaryTiles
from .constants import SECONDS_BETWEEN_REVIEWS
from .relief_tiles import ReliefTiles
from .tile_upkeep import TileUpkeep


class TilesModule(Module):
    name = "tiles"
    requires = (ArchiveStorage, TerrainService)

    async def on_startup(self, app: FastAPI) -> None:
        """The tile server watches this folder, so it has to exist before the first file."""
        Ports.of(app).get(ArchiveStorage).path("tiles").mkdir(parents=True, exist_ok=True)

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        config: Config = app.state.config
        if not config.section(SourcesConfig).collect:
            return ()
        ports = Ports.of(app)
        storage = ports.get(ArchiveStorage)
        upkeep = TileUpkeep(
            storage,
            CollectionRunRepository(),
            PlaceRepository(),
            BoundaryTiles(storage),
            ReliefTiles(storage, ports.get(TerrainService)),
        )
        return (Periodic("map tiles", upkeep.build_missing, every=SECONDS_BETWEEN_REVIEWS, first_after=60),)
