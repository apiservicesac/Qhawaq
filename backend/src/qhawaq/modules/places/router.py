from __future__ import annotations

import asyncio
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.shared.geojson_response import GeoJsonResponse
from qhawaq.shared.kept_answer import KeptAnswer

from .constants import CACHE_SECONDS
from .place_level import PlaceLevel
from .place_search import PlaceSearch
from .repository import PlaceRepository
from .schemas import PlaceResponse


class PlacesController:
    def __init__(self) -> None:
        self.places = PlaceRepository()
        self.found = PlaceSearch()
        self.router = APIRouter(
            prefix="/places",
            tags=["places"],
            dependencies=[Depends(RequestQuota.count_query), Depends(KeptAnswer(seconds=CACHE_SECONDS))],
        )
        self.router.add_api_route("", self.search, methods=["GET"], summary="Departments, provinces and districts")
        self.router.add_api_route("/{code}", self.get, methods=["GET"], summary="A place by its ubigeo")
        self.router.add_api_route(
            "/{code}/boundary",
            self.boundary,
            methods=["GET"],
            summary="Boundary of a place, in GeoJSON",
            response_class=GeoJsonResponse,
        )

    async def search(
        self,
        level: PlaceLevel | None = None,
        name: Annotated[str, Query(max_length=80, description="Part of the name, with or without accents")] = "",
        inside: Annotated[str, Query(max_length=6, description="Ubigeo of the place that contains them")] = "",
    ) -> list[PlaceResponse]:
        return [PlaceResponse.model_validate(place) for place in await self.found.search(level, name, inside)]

    async def get(self, code: str) -> PlaceResponse:
        return PlaceResponse.model_validate(await self.found.get(code))

    async def boundary(self, code: str) -> GeoJsonResponse:
        place = await self.places.get(code)
        named = [(place.area, {"code": place.code, "name": place.name})]
        return await asyncio.to_thread(GeoJsonResponse.of_features, named)
