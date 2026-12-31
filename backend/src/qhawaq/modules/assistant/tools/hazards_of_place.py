from __future__ import annotations

from typing import Annotated

from pydantic import Field

from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.hazards.hazard_search import HazardSearch
from qhawaq.modules.hazards.place_hazard_search import PlaceHazardSearch
from qhawaq.modules.hazards.schemas import LevelShareResponse
from qhawaq.modules.lookup.constants import HAZARD_SOURCES
from qhawaq.modules.places.found_place import FoundPlace
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.shared.peru_time import PeruTime

from ..bulletin_status import BulletinStatus
from ..place_naming import PlaceNaming
from ..schemas import PlaceHazardDayResponse, PlaceHazardKindResponse, PlaceHazardsAnswer


class HazardsOfPlace:
    name = "hazards_of_place"
    title = "Hazards of a department, province or district"
    description = (
        "Tells the hazards of a whole place, by its code: gully activation (huaicos), river floods, wildfires and "
        "weather warnings, today and the days ahead that each agency forecasts. For each day it gives the highest "
        "level that touches the place and what percent of it each level covers. Say the percent too: the highest "
        "level may cover only a corner."
    )

    def __init__(
        self,
        hazards: HazardSearch,
        touched: PlaceHazardSearch,
        places: PlaceSearch,
        naming: PlaceNaming,
        citations: SourceCitations,
    ) -> None:
        self.hazards = hazards
        self.touched = touched
        self.places = places
        self.naming = naming
        self.citations = citations

    async def answer(
        self, code: Annotated[str, Field(pattern=r"^(\d\d){1,3}$", description="Ubigeo of 2, 4 or 6 digits")]
    ) -> PlaceHazardsAnswer:
        place = await self.places.get(code)
        cited = await self.citations.cite(*HAZARD_SOURCES.values())
        found: list[PlaceHazardKindResponse] = []
        for kind, source in HAZARD_SOURCES.items():
            days = await self.days_of(kind, place)
            found.append(
                PlaceHazardKindResponse(
                    kind=kind,
                    status=BulletinStatus.of(bool(days)),
                    source=CitationResponse.of(cited[source]),
                    days=days,
                )
            )
        return PlaceHazardsAnswer(place=(await self.naming.describe([place]))[0], hazards=found)

    async def days_of(self, kind: HazardKind, place: FoundPlace) -> list[PlaceHazardDayResponse]:
        today = PeruTime.today()
        days = sorted(
            {
                bulletin["valid_on"]
                for bulletin in await self.hazards.bulletins()
                if bulletin["kind"] == kind and bulletin["valid_on"] >= today
            }
        )
        found: list[PlaceHazardDayResponse] = []
        for day in days:
            if await self.touched.has_bulletin(kind, day):
                touching = await self.touched.touched(kind, day, place.level, place.code, 1)
                found.append(
                    PlaceHazardDayResponse(
                        valid_on=day,
                        highest_level=touching[0].highest_level if touching else 0,
                        shares=[
                            LevelShareResponse.model_validate(share) for place in touching for share in place.shares
                        ],
                    )
                )
        return found
