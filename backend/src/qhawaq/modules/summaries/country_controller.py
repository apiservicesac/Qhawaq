from __future__ import annotations

from datetime import date

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Request

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.hazards.hazard_search import HazardSearch
from qhawaq.shared.kept_answer import KeptAnswer

from .cell_history import CellHistory
from .constants import CACHE_SECONDS, WEATHER_LAYER
from .country_day import CountryDay
from .schemas import CountryDayResponse, CountryWeekResponse, LayerDaysResponse


class CountryController:
    def __init__(self) -> None:
        self.router = APIRouter(
            prefix="/days",
            tags=["history"],
            dependencies=[Depends(RequestQuota.count_query), Depends(KeptAnswer(seconds=CACHE_SECONDS))],
        )
        self.router.add_api_route("", self.days, methods=["GET"], summary="The days each layer can be shown of")
        self.router.add_api_route(
            "/{day}", self.weather, methods=["GET"], summary="The weather of a day in every cell of the country"
        )
        self.router.add_api_route(
            "/{day}/week", self.week, methods=["GET"], summary="The rain of the seven days from one, added up by cell"
        )

    async def days(self, request: Request) -> list[LayerDaysResponse]:
        hazards = await HazardSearch().days()
        weather = await CellHistory(Ports.of(request.app).get(ArchiveStorage)).weather_days()
        return [
            *(LayerDaysResponse(layer=kind, days=days) for kind, days in hazards.items()),
            LayerDaysResponse(layer=WEATHER_LAYER, days=weather),
        ]

    async def weather(self, request: Request, day: date) -> CountryDayResponse:
        return await CountryDay(Ports.of(request.app).get(ArchiveStorage)).read(day)

    async def week(self, request: Request, day: date) -> CountryWeekResponse:
        return await CountryDay(Ports.of(request.app).get(ArchiveStorage)).week(day)
