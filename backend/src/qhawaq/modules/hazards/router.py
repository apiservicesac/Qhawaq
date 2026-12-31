from __future__ import annotations

import asyncio
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.modules.places.errors import InvalidZoneError
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.shared.geojson_response import GeoJsonResponse
from qhawaq.shared.peru_time import PeruTime

from .constants import WIDEST_ZONE_DEGREES
from .hazard_kind import HazardKind
from .hazard_search import HazardSearch
from .place_hazard_search import PlaceHazardSearch
from .schemas import BulletinResponse, PlaceHazardResponse, PlaceHazardsResponse


class HazardsController:
    def __init__(self, hazards: HazardSearch, places: PlaceHazardSearch, zones: ZoneReader) -> None:
        self.hazards = hazards
        self.places = places
        self.zones = zones
        self.router = APIRouter(prefix="/hazards", tags=["hazards"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route("", self.bulletins, methods=["GET"], summary="Bulletins in force")
        self.router.add_api_route(
            "/{kind}",
            self.areas,
            methods=["GET"],
            summary="Areas of a hazard that touch a zone, in GeoJSON",
            response_class=GeoJsonResponse,
        )

        self.router.add_api_route(
            "/{kind}/places", self.places_touched, methods=["GET"], summary="Places a hazard touches, the worst first"
        )

    async def bulletins(self) -> list[BulletinResponse]:
        return [BulletinResponse.model_validate(bulletin) for bulletin in await self.hazards.bulletins()]

    async def areas(
        self,
        kind: HazardKind,
        place: Annotated[str | None, Query(max_length=6, description="Ubigeo")] = None,
        box: Annotated[str | None, Query(max_length=100, description="west,south,east,north")] = None,
        day: Annotated[date | None, Query(description="Today when it is not given")] = None,
        minimum_level: Annotated[int, Query(ge=0, le=5)] = 0,
    ) -> GeoJsonResponse:
        zone = await self.zones.required(place, box)
        west, south, east, north = zone.bounds
        if max(east - west, north - south) > WIDEST_ZONE_DEGREES:
            raise InvalidZoneError(
                f"A zone has up to {WIDEST_ZONE_DEGREES} degrees by side; the whole country is in the downloads"
            )
        areas = await self.hazards.areas(kind, day or PeruTime.today(), zone, minimum_level)
        return await asyncio.to_thread(GeoJsonResponse.of_features, areas)

    async def places_touched(
        self,
        kind: HazardKind,
        level: Annotated[PlaceLevel, Query(description="Which places to list")] = PlaceLevel.PROVINCE,
        inside: Annotated[str, Query(max_length=6, description="Ubigeo of the place that contains them")] = "",
        minimum_level: Annotated[int, Query(ge=1, le=5)] = 1,
        day: Annotated[date | None, Query(description="Today when it is not given")] = None,
    ) -> PlaceHazardsResponse:
        chosen = day or PeruTime.today()
        return PlaceHazardsResponse(
            kind=kind,
            valid_on=chosen,
            in_force=await self.places.has_bulletin(kind, chosen),
            places=[
                PlaceHazardResponse.model_validate(place)
                for place in await self.places.touched(kind, chosen, level, inside, minimum_level)
            ],
        )
