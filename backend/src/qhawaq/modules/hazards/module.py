from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .bulletin_collector import BulletinCollector
from .hazard_source import GullySource, RiverFloodSource, WeatherWarningSource, WildfireSource
from .repository import HazardRepository


class HazardsModule(Module):
    name = "hazards"
    orm_model_modules = ("qhawaq.modules.hazards.models",)
    requires = (SourceCatalog, Downloader, ParsingProcess)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        bulletins = BulletinCollector(
            SenamhiMapService(ports.get(Downloader)), ports.get(ParsingProcess), HazardRepository()
        )
        ports.get(SourceCatalog).register(
            WeatherWarningSource(bulletins),
            GullySource(bulletins),
            WildfireSource(bulletins),
            RiverFloodSource(bulletins),
        )
