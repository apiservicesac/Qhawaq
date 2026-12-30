from __future__ import annotations

from dooservice_kernel.registry import Module

from .earthquakes.module import EarthquakesModule
from .forecast.module import ForecastModule
from .hazards.module import HazardsModule
from .observations.module import ObservationsModule
from .places.module import PlacesModule
from .sources.module import SourcesModule


class ModuleCatalog:
    """The only place that names every module. Each one imports only from those before it."""

    @staticmethod
    def enabled() -> list[Module]:
        return [
            SourcesModule(),
            PlacesModule(),
            HazardsModule(),
            EarthquakesModule(),
            ForecastModule(),
            ObservationsModule(),
        ]
