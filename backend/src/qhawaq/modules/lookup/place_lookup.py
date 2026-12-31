from __future__ import annotations

import asyncio
from collections.abc import Mapping
from datetime import UTC, datetime, timedelta

import h3
from shapely import Point

from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.earthquakes.earthquake_search import EarthquakeSearch
from qhawaq.modules.earthquakes.schemas import NearbyEarthquakeResponse
from qhawaq.modules.forecast.latest_forecast import LatestForecast
from qhawaq.modules.forecast.point_forecast import PointForecast
from qhawaq.modules.hazards.hazard_search import HazardSearch
from qhawaq.modules.places.constants import CELL_RESOLUTION
from qhawaq.modules.places.place_search import PlaceSearch
from qhawaq.modules.places.schemas import PlaceResponse
from qhawaq.modules.places.terrain_service import TerrainService
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_citations import SourceCitations
from qhawaq.modules.sources.source_report import SourceReport
from qhawaq.shared.peru_time import PeruTime

from .constants import (
    EARTHQUAKE_DAYS,
    EARTHQUAKE_KILOMETERS,
    EARTHQUAKE_SOURCES,
    FORECAST_SOURCE,
    HAZARD_SOURCES,
)
from .schemas import (
    ForecastResponse,
    ForecastStepResponse,
    HazardDayResponse,
    HazardResponse,
    LookupResponse,
    NearbyEarthquakesResponse,
)


class PlaceLookup:
    """Everything known of a point, each part with its source."""

    def __init__(
        self, terrain: TerrainService, forecast: LatestForecast, citations: SourceCitations, agency: AgencyInCharge
    ) -> None:
        self.terrain = terrain
        self.forecast = forecast
        self.citations = citations
        self.agency = agency
        self.places = PlaceSearch()
        self.hazards = HazardSearch()
        self.earthquakes = EarthquakeSearch(agency)

    async def at(self, point: Point) -> LookupResponse:
        places = await self.places.at(point)
        cited = await self.citations.cite(FORECAST_SOURCE, *HAZARD_SOURCES.values(), *EARTHQUAKE_SOURCES.values())
        altitude = await self.terrain.altitude(point)
        forecast, hazards, earthquakes = await asyncio.gather(
            self.forecast_of(point, altitude, cited), self.hazards_of(point, cited), self.earthquakes_of(point, cited)
        )
        return LookupResponse(
            latitude=point.y,
            longitude=point.x,
            altitude_meters=altitude,
            cell=h3.latlng_to_cell(point.y, point.x, CELL_RESOLUTION),
            places=[PlaceResponse.model_validate(place) for place in places],
            forecast=forecast,
            hazards=hazards,
            earthquakes=earthquakes,
        )

    async def forecast_of(
        self, point: Point, altitude: float, cited: Mapping[str, SourceReport]
    ) -> ForecastResponse | None:
        run = await self.forecast.get()
        if run is None:
            return None
        local = PointForecast.of(run, point, altitude, datetime.now(UTC))
        return ForecastResponse(
            source=CitationResponse.of(cited[FORECAST_SOURCE]),
            issued_at=local.issued_at,
            steps=[ForecastStepResponse.model_validate(step) for step in local.steps],
        )

    async def hazards_of(self, point: Point, cited: Mapping[str, SourceReport]) -> list[HazardResponse]:
        found = await self.hazards.at(point, PeruTime.today())
        return [
            HazardResponse(
                kind=kind,
                source=CitationResponse.of(cited[source]),
                days=[HazardDayResponse.model_validate(hazard) for hazard in found if hazard.kind == kind],
            )
            for kind, source in HAZARD_SOURCES.items()
        ]

    async def earthquakes_of(self, point: Point, cited: Mapping[str, SourceReport]) -> NearbyEarthquakesResponse:
        since = datetime.now(UTC) - timedelta(days=EARTHQUAKE_DAYS)
        agency = await self.agency.current()
        found = [
            NearbyEarthquakeResponse.model_validate(earthquake)
            for earthquake in await self.earthquakes.around(point, EARTHQUAKE_KILOMETERS, since)
        ]
        return NearbyEarthquakesResponse(
            source=CitationResponse.of(cited[EARTHQUAKE_SOURCES[agency]]),
            within_kilometers=EARTHQUAKE_KILOMETERS,
            since=since,
            count=len(found),
            strongest=max(found, key=lambda earthquake: earthquake.magnitude or 0, default=None),
            latest=next(iter(found), None),
        )
