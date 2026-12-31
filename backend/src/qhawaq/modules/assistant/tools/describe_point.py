from __future__ import annotations

from typing import Annotated

from pydantic import Field
from shapely import Point

from qhawaq.modules.lookup.place_lookup import PlaceLookup
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations

from ..bulletin_status import BulletinStatus
from ..constants import PLACE_SOURCE
from ..forecast_days import ForecastDays
from ..schemas import PointAnswer, PointHazardResponse


class DescribePoint:
    name = "describe_point"
    title = "Everything known of a point"
    description = (
        "Tells everything known of one coordinate of Peru: district, altitude, daily forecast of temperature, rain "
        "and wind for up to seven days, the level of each hazard exactly there, and the earthquakes within 100 "
        "kilometers in the last 30 days. For the weather of a district, use the coordinates find_places gives. "
        "For the hazards of a whole district or province use hazards_of_place, because one point may have none "
        "while the rest of the district does. Times are in UTC, five hours ahead of Peru."
    )

    def __init__(self, lookup: PlaceLookup, citations: SourceCitations) -> None:
        self.lookup = lookup
        self.citations = citations

    async def answer(
        self,
        latitude: Annotated[float, Field(ge=-90, le=90)],
        longitude: Annotated[float, Field(ge=-180, le=180)],
    ) -> PointAnswer:
        found = await self.lookup.at(Point(longitude, latitude))
        cited = await self.citations.cite(PLACE_SOURCE)
        return PointAnswer(
            source=CitationResponse.of(cited[PLACE_SOURCE]),
            latitude=found.latitude,
            longitude=found.longitude,
            altitude_meters=found.altitude_meters,
            places=found.places,
            forecast=ForecastDays.summarize(found.forecast) if found.forecast else None,
            hazards=[
                PointHazardResponse(
                    kind=hazard.kind,
                    status=BulletinStatus.of(bool(hazard.days)),
                    source=hazard.source,
                    days=hazard.days,
                )
                for hazard in found.hazards
            ],
            earthquakes=found.earthquakes,
        )
