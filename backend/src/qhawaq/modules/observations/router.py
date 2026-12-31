from __future__ import annotations

from fastapi import APIRouter, Depends

from qhawaq.modules.access.request_quota import RequestQuota

from .observation_search import ObservationSearch
from .schemas import AirportResponse, StationResponse


class ObservationsController:
    def __init__(self, observations: ObservationSearch) -> None:
        self.observations = observations
        self.router = APIRouter(tags=["observations"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route(
            "/airports", self.airports, methods=["GET"], summary="Last measurement of each airport"
        )
        self.router.add_api_route("/stations", self.stations, methods=["GET"], summary="SENAMHI's weather stations")

    async def airports(self) -> list[AirportResponse]:
        return [AirportResponse(**airport) for airport in await self.observations.airports()]

    async def stations(self) -> list[StationResponse]:
        return [StationResponse(**station) for station in await self.observations.stations()]
