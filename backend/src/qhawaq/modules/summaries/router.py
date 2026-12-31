from __future__ import annotations

from datetime import date, timedelta
from typing import Annotated

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Query, Request
import h3
from shapely import Point

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.constants import CELL_RESOLUTION
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .cell_history import CellHistory
from .constants import DAYS_AHEAD, LONGEST_HISTORY_DAYS
from .schemas import CellDayResponse, HistoryResponse


class HistoryController:
    def __init__(self) -> None:
        self.router = APIRouter(tags=["history"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route(
            "/history", self.history, methods=["GET"], summary="Daily summary around a point, past and forecast"
        )

    async def history(
        self,
        request: Request,
        latitude: Annotated[float, Query(ge=-90, le=90)],
        longitude: Annotated[float, Query(ge=-180, le=180)],
        start: Annotated[date | None, Query(description="Thirty days ago by default")] = None,
        end: Annotated[date | None, Query(description="The last day of the forecast by default")] = None,
    ) -> HistoryResponse:
        today = PeruTime.today()
        period = Period.of(
            start or today - timedelta(days=30), end or today + timedelta(days=DAYS_AHEAD), LONGEST_HISTORY_DAYS
        )
        await PlaceSearch().at(Point(longitude, latitude))
        cell = h3.latlng_to_cell(latitude, longitude, CELL_RESOLUTION)
        rows = await CellHistory(Ports.of(request.app).get(ArchiveStorage)).read(cell, period)
        return HistoryResponse(cell=cell, days=[CellDayResponse.model_validate(row) for row in rows])
