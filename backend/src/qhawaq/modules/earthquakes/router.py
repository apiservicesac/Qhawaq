from __future__ import annotations

from datetime import date, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .constants import LONGEST_SEARCH_DAYS
from .earthquake_search import EarthquakeSearch
from .schemas import EarthquakeResponse


class EarthquakesController:
    def __init__(self, earthquakes: EarthquakeSearch, zones: ZoneReader) -> None:
        self.earthquakes = earthquakes
        self.zones = zones
        self.router = APIRouter(
            prefix="/earthquakes", tags=["earthquakes"], dependencies=[Depends(RequestQuota.count_query)]
        )
        self.router.add_api_route("", self.search, methods=["GET"], summary="Earthquakes, the newest first")

    async def search(
        self,
        start: Annotated[
            date | None, Query(description="First day in Peru. Thirty days before the last by default")
        ] = None,
        end: Annotated[date | None, Query(description="Last day in Peru. Today by default")] = None,
        place: Annotated[str | None, Query(max_length=6, description="Ubigeo")] = None,
        box: Annotated[str | None, Query(max_length=100, description="west,south,east,north")] = None,
        minimum_magnitude: Annotated[float, Query(ge=0, le=10)] = 0,
        limit: Annotated[int, Query(ge=1, le=1000)] = 100,
    ) -> list[EarthquakeResponse]:
        last = end or PeruTime.today()
        period = Period.of(start or last - timedelta(days=30), last, LONGEST_SEARCH_DAYS)
        first = PeruTime.start_of(period.start)
        after_last = PeruTime.range_of(period.end)[1]
        zone = await self.zones.optional(place, box)
        found = await self.earthquakes.inside(zone, first, after_last, minimum_magnitude, limit)
        return [EarthquakeResponse.model_validate(earthquake) for earthquake in found]
