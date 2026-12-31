from __future__ import annotations

from datetime import date, datetime

from dooservice_kernel.http import Response

from qhawaq.modules.earthquakes.schemas import NearbyEarthquakeResponse
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.places.schemas import PlaceResponse
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.summaries.schemas import CellDayResponse

from .event_kind import EventKind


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


class PlaceEventResponse(Response):
    """Something that happened, or was warned of, in a day of a place. `at` is empty when the
    bulletin of the day was read on another one, and each kind fills only the fields it has."""

    kind: EventKind
    at: datetime | None
    read_at: datetime | None
    source: CitationResponse
    url: str
    level: int | None = None
    label: str = ""
    description: str = ""
    advice: str = ""
    magnitude: float | None = None
    depth_kilometers: float | None = None
    distance_kilometers: float | None = None
    precipitation_millimeters: float | None = None
    expected_on: date | None = None


class PlaceDayResponse(Response):
    """`bulletins` are the hazards there is a bulletin of, whether or not it touches the place."""

    day: date
    bulletins: list[HazardKind]
    weather: CellDayResponse | None
    events: list[PlaceEventResponse]


class PlaceTimelineResponse(Response):
    places: list[PlaceResponse]
    days: list[PlaceDayResponse]
