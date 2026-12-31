from __future__ import annotations

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.forecast.latest_forecast import LatestForecast
from qhawaq.modules.places.terrain_service import TerrainService
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.sources.source_catalog import SourceCatalog
from qhawaq.modules.sources.source_citations import SourceCitations

from .place_lookup import PlaceLookup
from .router import LookupController


class LookupModule(Module):
    name = "lookup"
    provides = (PlaceLookup,)
    requires = (TerrainService, LatestForecast, SourceCatalog)

    def __init__(self) -> None:
        self.routers = (LookupController().router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        runs = CollectionRunRepository()
        ports.provide(
            PlaceLookup,
            PlaceLookup(
                ports.get(TerrainService),
                ports.get(LatestForecast),
                SourceCitations(ports.get(SourceCatalog), runs),
                AgencyInCharge(runs),
            ),
        )
