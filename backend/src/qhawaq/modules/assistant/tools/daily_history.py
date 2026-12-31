from __future__ import annotations

from datetime import date, timedelta
from typing import Annotated

from pydantic import Field

from qhawaq.modules.lookup.constants import FORECAST_SOURCE, HAZARD_SOURCES
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.modules.summaries.cell_history import CellHistory
from qhawaq.modules.summaries.schemas import CellDayResponse
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from ..constants import LONGEST_HISTORY_DAYS
from ..schemas import HistoryAnswer


class DailyHistory:
    name = "daily_history"
    title = "Daily history of a place"
    description = (
        "Gives the days already kept around the center of a place: temperature, rain, wind, hazard levels and "
        "earthquakes, up to 92 days at once. Temperature and rain come from the forecast of each day, not from a "
        "rain gauge: say so. There is no data before `archive_starts`. For the days ahead use describe_point."
    )

    def __init__(self, history: CellHistory, places: PlaceSearch, citations: SourceCitations) -> None:
        self.history = history
        self.places = places
        self.citations = citations

    async def answer(
        self,
        code: Annotated[str, Field(pattern=r"^(\d\d){1,3}$", description="Ubigeo; a district is the most exact")],
        start: Annotated[date | None, Field(description="Thirty days before the last when it is not given")] = None,
        end: Annotated[date | None, Field(description="Today when it is not given")] = None,
    ) -> HistoryAnswer:
        last = end or PeruTime.today()
        period = Period.of(start or last - timedelta(days=30), last, LONGEST_HISTORY_DAYS)
        place = await self.places.get(code)
        days = [CellDayResponse.model_validate(row) for row in await self.history.read(place.cell, period)]
        rains = {day.day: day.precipitation_millimeters for day in days if day.precipitation_millimeters is not None}
        lows = [day.minimum_temperature_celsius for day in days if day.minimum_temperature_celsius is not None]
        highs = [day.maximum_temperature_celsius for day in days if day.maximum_temperature_celsius is not None]
        cited = await self.citations.cite(FORECAST_SOURCE, *HAZARD_SOURCES.values())
        return HistoryAnswer(
            sources=[CitationResponse.of(report) for report in cited.values()],
            place=place.name,
            cell=place.cell,
            start=period.start,
            end=period.end,
            archive_starts=self.history.first_day(),
            days_with_weather=len(rains),
            total_precipitation_millimeters=round(sum(rains.values()), 1) if rains else None,
            rainiest_day=max(rains, key=lambda day: rains[day], default=None),
            minimum_temperature_celsius=min(lows, default=None),
            maximum_temperature_celsius=max(highs, default=None),
            days=days,
        )
