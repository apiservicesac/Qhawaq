from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .cell_forecast_archive import CellForecastArchive
from .forecast_store import ForecastStore
from .gfs_service import GfsService
from .gfs_source import GfsSource


class ForecastModule(Module):
    name = "forecast"
    requires = (SourceCatalog, Downloader, ParsingProcess, ArchiveStorage, TableArchive)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        ports.get(SourceCatalog).register(
            GfsSource(
                GfsService(ports.get(Downloader), ports.get(ParsingProcess)),
                ForecastStore(ports.get(ArchiveStorage)),
                CellForecastArchive(ports.get(TableArchive)),
                CellRepository(),
            )
        )
