from __future__ import annotations

from datetime import timedelta

from shapely import Point

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.feature_collection import FeatureCollection
from qhawaq.modules.sources.geojson import GeoJson
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.sources.source import Source

from .models import WeatherStationModel
from .repository import ObservationRepository
from .station_properties import StationProperties


class StationSource(Source):
    name = "senamhi_estaciones"
    title = "Red de estaciones meteorológicas"
    agency = SenamhiMapService.AGENCY
    server = SenamhiMapService.SERVER
    interval = timedelta(days=30)

    LAYER = "g_99_01:99_01_001_03_001_000_0000_00_00"

    def __init__(self, service: SenamhiMapService, observations: ObservationRepository) -> None:
        self.service = service
        self.observations = observations

    async def collect(self) -> Collection:
        features = GeoJson.read(await self.service.read(self.LAYER), FeatureCollection[StationProperties]).features
        if not features:
            raise SourceDataError("The network of stations came empty")
        await self.observations.save_stations([self.station(feature.properties) for feature in features])
        return Collection(len(features))

    def station(self, properties: StationProperties) -> WeatherStationModel:
        return WeatherStationModel(
            code=properties.code,
            name=properties.name,
            category=properties.category or "",
            location=Point(properties.longitude, properties.latitude),
            altitude_meters=properties.altitude,
            department=properties.department or "",
            province=properties.province or "",
            district=properties.district or "",
        )
