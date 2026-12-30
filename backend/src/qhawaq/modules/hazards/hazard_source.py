from __future__ import annotations

from collections.abc import Sequence
from datetime import timedelta
from typing import ClassVar

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.sources.source import Source

from .bulletin_collector import BulletinCollector
from .hazard_layer import HazardLayer
from .hazard_layers import HazardLayers


class HazardSource(Source):
    agency = SenamhiMapService.AGENCY
    server = SenamhiMapService.SERVER
    interval = timedelta(hours=3)
    layers: ClassVar[Sequence[HazardLayer]]

    def __init__(self, bulletins: BulletinCollector) -> None:
        self.bulletins = bulletins

    async def collect(self) -> Collection:
        collections = [await self.bulletins.collect(layer) for layer in self.layers]
        return Collection(sum(collection.records for collection in collections), collections[0].data_time)


class RiverFloodSource(HazardSource):
    name = "senamhi_crecidas"
    title = "Crecidas de ríos, SONICS"
    layers = HazardLayers.RIVER_FLOODS


class GullySource(HazardSource):
    name = "senamhi_quebradas"
    title = "Activación de quebradas"
    layers = (HazardLayers.GULLIES,)


class WildfireSource(HazardSource):
    name = "senamhi_incendios"
    title = "Índice meteorológico de incendios"
    layers = (HazardLayers.WILDFIRES,)


class WeatherWarningSource(HazardSource):
    name = "senamhi_avisos"
    title = "Avisos meteorológicos nacionales"
    layers = (HazardLayers.WEATHER,)
