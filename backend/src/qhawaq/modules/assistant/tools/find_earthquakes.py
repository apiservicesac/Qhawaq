from __future__ import annotations

from datetime import date, timedelta
from typing import Annotated

from pydantic import Field

from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.earthquakes.constants import LONGEST_SEARCH_DAYS
from qhawaq.modules.earthquakes.earthquake_search import EarthquakeSearch
from qhawaq.modules.earthquakes.schemas import EarthquakeResponse
from qhawaq.modules.lookup.constants import EARTHQUAKE_SOURCES
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from ..constants import LONGEST_LIST, MOST_EARTHQUAKES_COUNTED
from ..schemas import EarthquakesAnswer


class FindEarthquakes:
    name = "find_earthquakes"
    title = "Earthquakes by date, place and magnitude"
    description = (
        "Counts and lists the earthquakes reported in the last year, the newest first, and tells the strongest. "
        "With `inside` only those whose epicenter is within that place: for the ones near a town, or under the "
        "sea, use describe_point or leave it empty. Without dates it covers the last 30 days. Times are in UTC, "
        "five hours ahead of Peru. Earthquakes cannot be predicted: never answer about future ones."
    )

    def __init__(
        self, earthquakes: EarthquakeSearch, zones: ZoneReader, agency: AgencyInCharge, citations: SourceCitations
    ) -> None:
        self.earthquakes = earthquakes
        self.zones = zones
        self.agency = agency
        self.citations = citations

    async def answer(
        self,
        start: Annotated[date | None, Field(description="First day in Peru")] = None,
        end: Annotated[date | None, Field(description="Last day in Peru. Today when it is not given")] = None,
        inside: Annotated[str, Field(max_length=6, description="Code of a place")] = "",
        minimum_magnitude: Annotated[float, Field(ge=0, le=10)] = 0,
        limit: Annotated[int, Field(ge=1, le=LONGEST_LIST, description="How many to list")] = 10,
    ) -> EarthquakesAnswer:
        last = end or PeruTime.today()
        period = Period.of(start or last - timedelta(days=30), last, LONGEST_SEARCH_DAYS)
        found = await self.earthquakes.inside(
            await self.zones.optional(inside, None),
            PeruTime.start_of(period.start),
            PeruTime.range_of(period.end)[1],
            minimum_magnitude,
            MOST_EARTHQUAKES_COUNTED,
        )
        listed = [EarthquakeResponse.model_validate(earthquake) for earthquake in found]
        source = EARTHQUAKE_SOURCES[await self.agency.current()]
        return EarthquakesAnswer(
            source=CitationResponse.of((await self.citations.cite(source))[source]),
            start=period.start,
            end=period.end,
            total=len(listed),
            strongest=max(listed, key=lambda earthquake: earthquake.magnitude or 0, default=None),
            earthquakes=listed[:limit],
        )
