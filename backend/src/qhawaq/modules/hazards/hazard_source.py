from __future__ import annotations

from collections.abc import Sequence
from datetime import timedelta
from typing import ClassVar

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.constants import SENAMHI_AGENCY, SENAMHI_PAGE, SENAMHI_SERVER
from qhawaq.modules.sources.source import Source

from .bulletin_collector import BulletinCollector
from .constants import GULLY_LAYER, RIVER_FLOOD_LAYERS, WILDFIRE_LAYER
from .hazard_layer import HazardLayer
from .warning_collector import WarningCollector


class HazardSource(Source):
    agency = SENAMHI_AGENCY
    server = SENAMHI_SERVER
    url = SENAMHI_PAGE
    interval = timedelta(hours=3)
    layers: ClassVar[Sequence[HazardLayer]]

    def __init__(self, bulletins: BulletinCollector) -> None:
        self.bulletins = bulletins

    async def collect(self) -> Collection:
        collections = [await self.bulletins.collect(layer) for layer in self.layers]
        return Collection(sum(collection.records for collection in collections), collections[0].data_time)


class RiverFloodSource(HazardSource):
    name = "senamhi_river_floods"
    title = "River floods, SONICS"
    layers = RIVER_FLOOD_LAYERS


class GullySource(HazardSource):
    name = "senamhi_gullies"
    title = "Gully activation"
    layers = (GULLY_LAYER,)


class WildfireSource(HazardSource):
    name = "senamhi_wildfires"
    title = "Wildfire weather index"
    layers = (WILDFIRE_LAYER,)


class WeatherWarningSource(Source):
    name = "senamhi_weather_warnings"
    title = "National weather warnings"
    agency = SENAMHI_AGENCY
    server = SENAMHI_SERVER
    url = SENAMHI_PAGE
    interval = timedelta(hours=3)

    def __init__(self, warnings: WarningCollector) -> None:
        self.warnings = warnings

    async def collect(self) -> Collection:
        return await self.warnings.collect()
