from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .igp_source import IgpSource
from .repository import EarthquakeRepository
from .revision_window import RevisionWindow
from .usgs_source import UsgsSource


class EarthquakesModule(Module):
    name = "earthquakes"
    orm_model_modules = ("qhawaq.modules.earthquakes.models",)
    requires = (SourceCatalog, Downloader)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        downloader = ports.get(Downloader)
        earthquakes = EarthquakeRepository()
        window = RevisionWindow(earthquakes)
        ports.get(SourceCatalog).register(
            IgpSource(downloader, earthquakes, window), UsgsSource(downloader, earthquakes, window)
        )
