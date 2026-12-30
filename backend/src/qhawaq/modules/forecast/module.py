from __future__ import annotations

from pathlib import Path

from dooservice_kernel.config import Config
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .config import ForecastConfig
from .forecast_store import ForecastStore
from .gfs_service import GfsService
from .gfs_source import GfsSource


class ForecastModule(Module):
    name = "forecast"
    config_sections = (ForecastConfig,)
    requires = (SourceCatalog, Downloader, ParsingProcess)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        config: Config = app.state.config
        directory = Path(config.section(ForecastConfig).directory)
        directory.mkdir(parents=True, exist_ok=True)
        ports.get(SourceCatalog).register(
            GfsSource(GfsService(ports.get(Downloader), ports.get(ParsingProcess)), ForecastStore(directory))
        )
