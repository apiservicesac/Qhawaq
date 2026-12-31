from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.archive.daily_dataset_catalog import DailyDatasetCatalog
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .airport_dataset import AirportDataset
from .airport_source import AirportSource
from .observation_search import ObservationSearch
from .repository import ObservationRepository
from .router import ObservationsController
from .station_source import StationSource


class ObservationsModule(Module):
    name = "observations"
    orm_model_modules = ("qhawaq.modules.observations.models",)
    requires = (SourceCatalog, Downloader, DailyDatasetCatalog)

    def __init__(self) -> None:
        self.routers = (ObservationsController(ObservationSearch()).router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        downloader = ports.get(Downloader)
        observations = ObservationRepository()
        ports.get(DailyDatasetCatalog).register(AirportDataset(observations))
        ports.get(SourceCatalog).register(
            AirportSource(downloader, observations), StationSource(SenamhiMapService(downloader), observations)
        )
