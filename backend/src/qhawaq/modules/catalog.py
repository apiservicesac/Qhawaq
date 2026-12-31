from __future__ import annotations

from dooservice_kernel.registry import Module

from .access.module import AccessModule
from .archive.module import ArchiveModule
from .assistant.module import AssistantModule
from .downloads.module import DownloadsModule
from .earthquakes.module import EarthquakesModule
from .forecast.module import ForecastModule
from .geoserver.module import GeoserverModule
from .hazards.module import HazardsModule
from .layers.module import LayersModule
from .lookup.module import LookupModule
from .observations.module import ObservationsModule
from .places.module import PlacesModule
from .satellite.module import SatelliteModule
from .sources.module import SourcesModule
from .summaries.module import SummariesModule
from .tiles.module import TilesModule


class ModuleCatalog:
    """The only place that names every module. Each one imports only from those before it."""

    @staticmethod
    def enabled() -> list[Module]:
        return [
            AccessModule(),
            SourcesModule(),
            ArchiveModule(),
            PlacesModule(),
            HazardsModule(),
            EarthquakesModule(),
            ForecastModule(),
            ObservationsModule(),
            SatelliteModule(),
            SummariesModule(),
            LayersModule(),
            TilesModule(),
            GeoserverModule(),
            LookupModule(),
            DownloadsModule(),
            AssistantModule(),
        ]
