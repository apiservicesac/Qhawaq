from __future__ import annotations

from datetime import date
from typing import Annotated

from pydantic import Field

from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.hazards.place_hazard_search import PlaceHazardSearch
from qhawaq.modules.hazards.schemas import PlaceHazardResponse
from qhawaq.modules.lookup.constants import HAZARD_SOURCES
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.shared.peru_time import PeruTime

from ..bulletin_status import BulletinStatus
from ..constants import LONGEST_LIST
from ..schemas import PlacesAtRiskAnswer


class PlacesAtRisk:
    name = "places_at_risk"
    title = "Places by hazard level"
    description = (
        "Lists the departments, provinces or districts that a hazard touches at or above a level on one day, the "
        "worst first, with the percent of each place that each level covers. Answers questions such as «which "
        "provinces of Piura have gullies at level 4». `total` counts them all, even when the list is cut."
    )

    def __init__(self, touched: PlaceHazardSearch, citations: SourceCitations) -> None:
        self.touched = touched
        self.citations = citations

    async def answer(
        self,
        kind: HazardKind,
        level: Annotated[PlaceLevel, Field(description="Which places to list")] = PlaceLevel.PROVINCE,
        inside: Annotated[str, Field(max_length=6, description="Code of the place that contains them")] = "",
        minimum_level: Annotated[int, Field(ge=1, le=5, description="River floods reach 3 and gullies 4")] = 1,
        day: Annotated[date | None, Field(description="A day in Peru. Today when it is not given")] = None,
    ) -> PlacesAtRiskAnswer:
        chosen = day or PeruTime.today()
        found = await self.touched.touched(kind, chosen, level, inside, minimum_level)
        source = HAZARD_SOURCES[kind]
        return PlacesAtRiskAnswer(
            kind=kind,
            valid_on=chosen,
            status=BulletinStatus.of(await self.touched.has_bulletin(kind, chosen)),
            source=CitationResponse.of((await self.citations.cite(source))[source]),
            level=level,
            minimum_level=minimum_level,
            total=len(found),
            places=[PlaceHazardResponse.model_validate(place) for place in found[:LONGEST_LIST]],
        )
