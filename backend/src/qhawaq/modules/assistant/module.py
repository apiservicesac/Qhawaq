from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI
from starlette.routing import Route

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.earthquakes.earthquake_search import EarthquakeSearch
from qhawaq.modules.hazards.hazard_search import HazardSearch
from qhawaq.modules.hazards.place_hazard_search import PlaceHazardSearch
from qhawaq.modules.lookup.place_lookup import PlaceLookup
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.sources.source_catalog import SourceCatalog
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.modules.summaries.cell_history import CellHistory

from .assistant_endpoint import AssistantEndpoint
from .assistant_server import AssistantServer
from .constants import ASSISTANT_PATH
from .place_naming import PlaceNaming
from .tool import AssistantTool
from .tools.daily_history import DailyHistory
from .tools.describe_point import DescribePoint
from .tools.find_earthquakes import FindEarthquakes
from .tools.find_places import FindPlaces
from .tools.hazards_of_place import HazardsOfPlace
from .tools.places_at_risk import PlacesAtRisk
from .tools.source_states import SourceStates


class AssistantModule(Module):
    name = "assistant"
    provides = (AssistantEndpoint,)
    requires = (PlaceLookup, ArchiveStorage, SourceCatalog)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        endpoint = AssistantEndpoint(AssistantServer(self.tools(ports)))
        ports.provide(AssistantEndpoint, endpoint)
        app.router.routes.append(Route(ASSISTANT_PATH, endpoint))

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        return (Ports.of(app).get(AssistantEndpoint),)

    def tools(self, ports: Ports) -> Sequence[AssistantTool]:
        runs = CollectionRunRepository()
        agency = AgencyInCharge(runs)
        catalog = ports.get(SourceCatalog)
        citations = SourceCitations(catalog, runs)
        places = PlaceSearch()
        naming = PlaceNaming(places)
        touched = PlaceHazardSearch()
        return (
            FindPlaces(places, naming, citations),
            DescribePoint(ports.get(PlaceLookup), citations),
            HazardsOfPlace(HazardSearch(), touched, places, naming, citations),
            PlacesAtRisk(touched, citations),
            FindEarthquakes(EarthquakeSearch(agency), ZoneReader(PlaceRepository()), agency, citations),
            DailyHistory(CellHistory(ports.get(ArchiveStorage)), places, citations),
            SourceStates(catalog, citations),
        )
