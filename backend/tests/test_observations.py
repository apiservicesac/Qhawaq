from __future__ import annotations

import httpx2

from qhawaq.modules.observations.airport_source import AirportSource
from qhawaq.modules.observations.models import AirportObservationModel, WeatherStationModel
from qhawaq.modules.observations.repository import ObservationRepository
from qhawaq.modules.observations.station_source import StationSource
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase


class ObservationServers:
    def answer(self, request: httpx2.Request) -> httpx2.Response:
        if "senamhi" in request.url.host:
            return httpx2.Response(200, json={"features": [{"properties": self.station()}]})
        steady = self.report() | {"obsTime": 1798671600, "wdir": 210, "temp": 21}
        return httpx2.Response(200, json=[self.report(), self.report(), steady])

    def report(self) -> dict[str, object]:
        return {
            "icaoId": "SPJC",
            "obsTime": 1798668000,
            "lat": -12.02,
            "lon": -77.11,
            "elev": 34,
            "name": "Lima/Chavez Intl",
            "rawOb": "METAR SPJC",
            "temp": None,
            "wspd": 3,
            "wdir": "VRB",
        }

    def station(self) -> dict[str, object]:
        return {"codigo": "100011", "estacion": "Campo de Marte", "latitud": -12.07, "longitud": -77.04}


class TestObservations:
    async def test_reports_with_changing_wind_or_no_temperature_are_kept_once(self) -> None:
        server = AgencyServer(ObservationServers().answer)
        async with MigratedDatabase():
            source = AirportSource(server.downloader(), ObservationRepository())
            await source.collect()
            assert (await source.collect()).records == 2

            changing, steady = await AirportObservationModel.all().order_by("observed_at")
            assert (changing.wind_direction_degrees, changing.temperature_celsius) == (None, None)
            assert (steady.wind_direction_degrees, steady.temperature_celsius) == (210, 21)

    async def test_stations_may_lack_optional_data(self) -> None:
        server = AgencyServer(ObservationServers().answer)
        async with MigratedDatabase():
            await StationSource(SenamhiMapService(server.downloader()), ObservationRepository()).collect()
            station = await WeatherStationModel.get(code="100011")
            assert (station.name, station.altitude_meters) == ("Campo de Marte", None)
