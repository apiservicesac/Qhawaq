from __future__ import annotations

from datetime import date, timedelta
from typing import Annotated

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Query, Request
from shapely import Point

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .constants import LONGEST_TIMELINE_DAYS, TIMELINE_DAYS
from .place_lookup import PlaceLookup
from .place_timeline import PlaceTimeline
from .schemas import LookupResponse, PlaceTimelineResponse


class LookupController:
    def __init__(self) -> None:
        self.router = APIRouter(tags=["place"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route(
            "/place",
            self.look_up,
            methods=["GET"],
            summary="Everything known of a point: forecast, hazards, earthquakes",
        )
        self.router.add_api_route(
            "/place/timeline", self.timeline, methods=["GET"], summary="What happened in a place, day by day"
        )

    async def look_up(
        self,
        request: Request,
        latitude: Annotated[float, Query(ge=-90, le=90)],
        longitude: Annotated[float, Query(ge=-180, le=180)],
    ) -> LookupResponse:
        return await Ports.of(request.app).get(PlaceLookup).at(Point(longitude, latitude))

    async def timeline(
        self,
        request: Request,
        latitude: Annotated[float, Query(ge=-90, le=90)],
        longitude: Annotated[float, Query(ge=-180, le=180)],
        start: Annotated[date | None, Query(description="Seven days that end in the last one by default")] = None,
        end: Annotated[date | None, Query(description="Today by default")] = None,
    ) -> PlaceTimelineResponse:
        last = end or PeruTime.today()
        period = Period.of(start or last - timedelta(days=TIMELINE_DAYS - 1), last, LONGEST_TIMELINE_DAYS)
        return await Ports.of(request.app).get(PlaceTimeline).of(Point(longitude, latitude), period)
