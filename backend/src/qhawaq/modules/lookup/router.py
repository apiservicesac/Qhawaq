from __future__ import annotations

from typing import Annotated

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Query, Request
from shapely import Point

from qhawaq.modules.access.request_quota import RequestQuota

from .place_lookup import PlaceLookup
from .schemas import LookupResponse


class LookupController:
    def __init__(self) -> None:
        self.router = APIRouter(tags=["place"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route(
            "/place",
            self.look_up,
            methods=["GET"],
            summary="Everything known of a point: forecast, hazards, earthquakes",
        )

    async def look_up(
        self,
        request: Request,
        latitude: Annotated[float, Query(ge=-90, le=90)],
        longitude: Annotated[float, Query(ge=-180, le=180)],
    ) -> LookupResponse:
        return await Ports.of(request.app).get(PlaceLookup).at(Point(longitude, latitude))
