from __future__ import annotations

from datetime import date, datetime

from dooservice_kernel.http import Response

from qhawaq.modules.earthquakes.schemas import NearbyEarthquakeResponse
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.places.schemas import PlaceResponse
from qhawaq.modules.sources.schemas import CitationResponse


class ForecastStepResponse(Response):
    """Rain is what falls in the three hours that end at `time`."""

    time: datetime
    temperature_celsius: float
    precipitation_millimeters: float
    wind_meters_per_second: float
    wind_from_degrees: int


class ForecastResponse(Response):
    source: CitationResponse
    issued_at: datetime
    steps: list[ForecastStepResponse]


class HazardDayResponse(Response):
    """Level 0 is that the agency gives none there. An empty level comes with the agency's own
    words in `label`."""

    valid_on: date
    level: int | None
    label: str
    description: str
    advice: str


class HazardResponse(Response):
    """Without days there is no bulletin in force, which is not the same as no hazard."""

    kind: HazardKind
    source: CitationResponse
    days: list[HazardDayResponse]


class NearbyEarthquakesResponse(Response):
    source: CitationResponse
    within_kilometers: int
    since: datetime
    count: int
    strongest: NearbyEarthquakeResponse | None
    latest: NearbyEarthquakeResponse | None


class LookupResponse(Response):
    latitude: float
    longitude: float
    altitude_meters: float
    cell: str
    places: list[PlaceResponse]
    forecast: ForecastResponse | None
    hazards: list[HazardResponse]
    earthquakes: NearbyEarthquakesResponse
