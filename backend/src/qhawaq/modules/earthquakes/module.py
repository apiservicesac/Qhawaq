from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.archive.daily_dataset_catalog import DailyDatasetCatalog
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .agency_in_charge import AgencyInCharge
from .earthquake_dataset import EarthquakeDataset
from .earthquake_search import EarthquakeSearch
from .igp_source import IgpSource
from .repository import EarthquakeRepository
from .revision_window import RevisionWindow
from .router import EarthquakesController
from .usgs_source import UsgsSource


class EarthquakesModule(Module):
    name = "earthquakes"
    orm_model_modules = ("qhawaq.modules.earthquakes.models",)
    requires = (SourceCatalog, Downloader, DailyDatasetCatalog)

    def __init__(self) -> None:
        search = EarthquakeSearch(AgencyInCharge(CollectionRunRepository()))
        self.routers = (EarthquakesController(search, ZoneReader(PlaceRepository())).router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        downloader = ports.get(Downloader)
        earthquakes = EarthquakeRepository()
        window = RevisionWindow(earthquakes)
        ports.get(DailyDatasetCatalog).register(EarthquakeDataset(earthquakes))
        ports.get(SourceCatalog).register(
            IgpSource(downloader, earthquakes, window), UsgsSource(downloader, earthquakes, window)
        )
