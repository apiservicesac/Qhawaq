from __future__ import annotations

from datetime import timedelta

from shapely import Point

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.constants import SENAMHI_AGENCY, SENAMHI_PAGE, SENAMHI_SERVER
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.feature_collection import FeatureCollection
from qhawaq.modules.sources.geojson import GeoJson
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.sources.source import Source

from .constants import STATION_LAYER
from .models import WeatherStationModel
from .repository import ObservationRepository
from .station_properties import StationProperties


class StationSource(Source):
    name = "senamhi_stations"
    title = "Network of weather stations"
    agency = SENAMHI_AGENCY
    server = SENAMHI_SERVER
    url = SENAMHI_PAGE
    interval = timedelta(days=30)

    def __init__(self, service: SenamhiMapService, observations: ObservationRepository) -> None:
        self.service = service
        self.observations = observations

    async def collect(self) -> Collection:
        features = GeoJson.read(await self.service.read(STATION_LAYER), FeatureCollection[StationProperties]).features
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
