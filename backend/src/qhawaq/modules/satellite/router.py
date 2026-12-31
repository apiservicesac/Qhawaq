from __future__ import annotations

from datetime import date, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .constants import LONGEST_SEARCH_DAYS
from .event_search import EventSearch
from .schemas import NaturalEventResponse


class SatelliteController:
    def __init__(self, events: EventSearch) -> None:
        self.events = events
        self.router = APIRouter(
            prefix="/natural-events", tags=["satellite"], dependencies=[Depends(RequestQuota.count_query)]
        )
        self.router.add_api_route(
            "", self.search, methods=["GET"], summary="Floods, wildfires and other events NASA follows"
        )

    async def search(
        self,
        start: Annotated[date | None, Query(description="Thirty days before the last by default")] = None,
        end: Annotated[date | None, Query(description="Today by default")] = None,
    ) -> list[NaturalEventResponse]:
        last = end or PeruTime.today()
        period = Period.of(start or last - timedelta(days=30), last, LONGEST_SEARCH_DAYS)
        found = await self.events.between(PeruTime.start_of(period.start), PeruTime.range_of(period.end)[1])
        return [NaturalEventResponse.model_validate(event) for event in found]
