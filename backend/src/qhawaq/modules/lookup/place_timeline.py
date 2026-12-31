from __future__ import annotations

from collections.abc import Mapping
from datetime import date, datetime, timedelta

import h3
from shapely import Point

from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.earthquakes.earthquake_search import EarthquakeSearch
from qhawaq.modules.forecast.latest_forecast import LatestForecast
from qhawaq.modules.hazards.hazard_search import HazardSearch
from qhawaq.modules.places.constants import CELL_RESOLUTION
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.places.schemas import PlaceResponse
from qhawaq.modules.satellite.event_search import EventSearch
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.modules.summaries.cell_history import CellHistory
from qhawaq.modules.summaries.constants import DAYS_AHEAD
from qhawaq.modules.summaries.schemas import CellDayResponse
from qhawaq.shared.constants import PERU_ZONE
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .constants import (
    EARTHQUAKE_SOURCES,
    FELT_KILOMETERS,
    FORECAST_SOURCE,
    HAZARD_SOURCES,
    HEAVY_RAIN_MILLIMETERS,
    NATURAL_EVENT_KILOMETERS,
    NATURAL_EVENT_SOURCE,
)
from .event_teller import EventTeller
from .schemas import PlaceDayResponse, PlaceEventResponse, PlaceTimelineResponse


class PlaceTimeline:
    """What happened in a place, day by day."""

    def __init__(
        self, history: CellHistory, forecast: LatestForecast, citations: SourceCitations, agency: AgencyInCharge
    ) -> None:
        self.history = history
        self.forecast = forecast
        self.citations = citations
        self.agency = agency
        self.places = PlaceSearch()
        self.hazards = HazardSearch()
        self.earthquakes = EarthquakeSearch(agency)
        self.natural_events = EventSearch()
        self.teller = EventTeller()

    async def of(self, point: Point, period: Period) -> PlaceTimelineResponse:
        places = await self.places.at(point)
        sources = await self.sources()
        cell = h3.latlng_to_cell(point.y, point.x, CELL_RESOLUTION)
        weather = {day.day: day for day in await self.weather(cell, period)}
        hazards = [hazard for hazard in await self.hazards.at(point, period.start) if hazard.valid_on <= period.end]
        told = [
            *(
                (hazard.valid_on, self.teller.hazard(hazard, sources[HAZARD_SOURCES[hazard.kind]]))
                for hazard in hazards
                if hazard.level != 0
            ),
            *await self.earthquakes_of(point, period, sources),
            *await self.natural_events_of(point, period, sources),
            *await self.heavy_rain(cell, sources),
        ]
        return PlaceTimelineResponse(
            places=[PlaceResponse.model_validate(place) for place in places],
            days=[
                PlaceDayResponse(
                    day=day,
                    bulletins=[hazard.kind for hazard in hazards if hazard.valid_on == day],
                    weather=weather.get(day),
                    events=sorted((event for told_on, event in told if told_on == day), key=self.moment),
                )
                for day in period.days()
            ],
        )

    async def sources(self) -> Mapping[str, CitationResponse]:
        cited = await self.citations.cite(
            FORECAST_SOURCE, NATURAL_EVENT_SOURCE, *HAZARD_SOURCES.values(), *EARTHQUAKE_SOURCES.values()
        )
        return {name: CitationResponse.of(report) for name, report in cited.items()}

    async def weather(self, cell: str, period: Period) -> list[CellDayResponse]:
        return [CellDayResponse.model_validate(row) for row in await self.history.read(cell, period)]

    async def earthquakes_of(
        self, point: Point, period: Period, sources: Mapping[str, CitationResponse]
    ) -> list[tuple[date, PlaceEventResponse]]:
        source = sources[EARTHQUAKE_SOURCES[await self.agency.current()]]
        found = await self.earthquakes.around(point, FELT_KILOMETERS, PeruTime.start_of(period.start))
        return [(self.day_of(shake.occurred_at), self.teller.earthquake(shake, source)) for shake in found]

    async def natural_events_of(
        self, point: Point, period: Period, sources: Mapping[str, CitationResponse]
    ) -> list[tuple[date, PlaceEventResponse]]:
        start, end = PeruTime.start_of(period.start), PeruTime.range_of(period.end)[1]
        found = await self.natural_events.around(point, NATURAL_EVENT_KILOMETERS, start, end)
        source = sources[NATURAL_EVENT_SOURCE]
        return [(self.day_of(event.started_at), self.teller.natural_event(event, source)) for event in found]

    async def heavy_rain(
        self, cell: str, sources: Mapping[str, CitationResponse]
    ) -> list[tuple[date, PlaceEventResponse]]:
        """The rainiest day the forecast in force sees, told on the day it was issued."""
        run = await self.forecast.get()
        if run is None:
            return []
        issued_on = self.day_of(run.issued_at)
        ahead = Period(issued_on, issued_on + timedelta(days=DAYS_AHEAD))
        rain = [(day.precipitation_millimeters or 0, day.day) for day in await self.weather(cell, ahead)]
        millimeters, day = max(rain, default=(0, issued_on))
        if millimeters < HEAVY_RAIN_MILLIMETERS:
            return []
        return [(issued_on, self.teller.heavy_rain(run.issued_at, day, millimeters, sources[FORECAST_SOURCE]))]

    @staticmethod
    def day_of(moment: datetime) -> date:
        return moment.astimezone(PERU_ZONE).date()

    @staticmethod
    def moment(event: PlaceEventResponse) -> float:
        return event.at.timestamp() if event.at else 0
