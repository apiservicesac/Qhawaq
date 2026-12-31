from __future__ import annotations

from typing import Annotated

from pydantic import Field

from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations

from ..constants import LONGEST_LIST, PLACE_SOURCE
from ..place_naming import PlaceNaming
from ..schemas import PlacesAnswer


class FindPlaces:
    name = "find_places"
    title = "Find departments, provinces and districts"
    description = (
        "Finds places of Peru by part of their name, with or without accents, and gives their official code "
        "(ubigeo), what contains them, altitude and coordinates. Use it first whenever another tool needs a code. "
        "Towns and neighborhoods are not here: only departments, provinces and districts."
    )

    def __init__(self, places: PlaceSearch, naming: PlaceNaming, citations: SourceCitations) -> None:
        self.places = places
        self.naming = naming
        self.citations = citations

    async def answer(
        self,
        name: Annotated[str, Field(max_length=80, description="Part of the name. Empty lists all")] = "",
        level: PlaceLevel | None = None,
        inside: Annotated[str, Field(max_length=6, description="Code of the place that contains them")] = "",
    ) -> PlacesAnswer:
        found = await self.places.search(level, name, inside)
        cited = await self.citations.cite(PLACE_SOURCE)
        return PlacesAnswer(
            source=CitationResponse.of(cited[PLACE_SOURCE]),
            total=len(found),
            places=await self.naming.describe(found[:LONGEST_LIST]),
        )
