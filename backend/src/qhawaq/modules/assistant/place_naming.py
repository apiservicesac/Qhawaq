from __future__ import annotations

from collections.abc import Sequence

from qhawaq.modules.places.found_place import FoundPlace
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.places.schemas import PlaceResponse

from .schemas import FoundPlaceResponse


class PlaceNaming:
    """Adds to each place the names of the ones that contain it, because many share theirs."""

    def __init__(self, places: PlaceSearch) -> None:
        self.places = places

    async def describe(self, places: Sequence[FoundPlace]) -> list[FoundPlaceResponse]:
        containers = {code for place in places for code in self.containers_of(place.code)}
        names = {code: (await self.places.get(code)).name for code in sorted(containers)}
        return [
            FoundPlaceResponse(
                **PlaceResponse.model_validate(place).model_dump(),
                inside=", ".join(names[code] for code in self.containers_of(place.code)),
            )
            for place in places
        ]

    @staticmethod
    def containers_of(code: str) -> list[str]:
        """The nearest first: the province and then the department."""
        return [code[:length] for length in (4, 2) if length < len(code)]
