from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .eonet_source import EonetSource
from .event_search import EventSearch
from .repository import NaturalEventRepository
from .router import SatelliteController


class SatelliteModule(Module):
    name = "satellite"
    orm_model_modules = ("qhawaq.modules.satellite.models",)
    requires = (SourceCatalog, Downloader)

    def __init__(self) -> None:
        self.routers = (SatelliteController(EventSearch()).router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        ports.get(SourceCatalog).register(EonetSource(ports.get(Downloader), NaturalEventRepository()))
