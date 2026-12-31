from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .boundary_source import BoundarySource
from .cell_repository import CellRepository
from .cell_source import CellSource
from .repository import PlaceRepository
from .router import PlacesController
from .terrain_service import TerrainService


class PlacesModule(Module):
    name = "places"
    orm_model_modules = ("qhawaq.modules.places.models",)
    provides = (TerrainService,)
    requires = (SourceCatalog, Downloader, ParsingProcess, ArchiveStorage)

    def __init__(self) -> None:
        self.routers = (PlacesController().router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        downloader = ports.get(Downloader)
        parsing = ports.get(ParsingProcess)
        terrain = TerrainService(downloader, parsing, ports.get(ArchiveStorage))
        ports.provide(TerrainService, terrain)
        places = PlaceRepository()
        ports.get(SourceCatalog).register(
            BoundarySource(downloader, parsing, terrain, places),
            CellSource(parsing, terrain, places, CellRepository()),
        )
