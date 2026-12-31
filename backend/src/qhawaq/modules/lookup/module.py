from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.forecast.latest_forecast import LatestForecast
from qhawaq.modules.places.terrain_service import TerrainService
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.sources.source_catalog import SourceCatalog
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.modules.summaries.cell_history import CellHistory

from .place_lookup import PlaceLookup
from .place_timeline import PlaceTimeline
from .router import LookupController


class LookupModule(Module):
    name = "lookup"
    provides = (PlaceLookup, PlaceTimeline)
    requires = (ArchiveStorage, TerrainService, LatestForecast, SourceCatalog)

    def __init__(self) -> None:
        self.routers = (LookupController().router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        runs = CollectionRunRepository()
        forecast = ports.get(LatestForecast)
        citations = SourceCitations(ports.get(SourceCatalog), runs)
        agency = AgencyInCharge(runs)
        ports.provide(PlaceLookup, PlaceLookup(ports.get(TerrainService), forecast, citations, agency))
        history = CellHistory(ports.get(ArchiveStorage))
        ports.provide(PlaceTimeline, PlaceTimeline(history, forecast, citations, agency))
