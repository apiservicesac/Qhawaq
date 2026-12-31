from __future__ import annotations

from datetime import date, datetime

from dooservice_kernel.http import Response

from qhawaq.modules.earthquakes.schemas import EarthquakeResponse
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.hazards.schemas import LevelShareResponse, PlaceHazardResponse
from qhawaq.modules.lookup.schemas import HazardDayResponse, NearbyEarthquakesResponse
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.places.schemas import PlaceResponse
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.summaries.schemas import CellDayResponse

from .bulletin_status import BulletinStatus
from .constants import NOTICE


class Answer(Response):
    notice: str = NOTICE


class FoundPlaceResponse(PlaceResponse):
    """`inside` names what contains the place."""

    inside: str


class PlacesAnswer(Answer):
    source: CitationResponse
    total: int
    places: list[FoundPlaceResponse]


class ForecastDayResponse(Response):
    """Without `whole_day`, the values are only of the hours the forecast covers of that day."""

    day: date
    whole_day: bool
    minimum_temperature_celsius: float
    maximum_temperature_celsius: float
    precipitation_millimeters: float
    maximum_wind_kilometers_per_hour: float


class ForecastAnswer(Response):
    source: CitationResponse
    issued_at: datetime
    days: list[ForecastDayResponse]


class PointHazardResponse(Response):
    kind: HazardKind
    status: BulletinStatus
    source: CitationResponse
    days: list[HazardDayResponse]


class PointAnswer(Answer):
    """`source` is the one of the places; the rest carry their own."""

    source: CitationResponse
    latitude: float
    longitude: float
    altitude_meters: float
    places: list[PlaceResponse]
    forecast: ForecastAnswer | None
    hazards: list[PointHazardResponse]
    earthquakes: NearbyEarthquakesResponse


class PlaceHazardDayResponse(Response):
    """`shares` tells how much of the place each level covers. Level 0 is that none touches it."""

    valid_on: date
    highest_level: int | None
    shares: list[LevelShareResponse]


class PlaceHazardKindResponse(Response):
    kind: HazardKind
    status: BulletinStatus
    source: CitationResponse
    days: list[PlaceHazardDayResponse]


class PlaceHazardsAnswer(Answer):
    place: FoundPlaceResponse
    hazards: list[PlaceHazardKindResponse]


class PlacesAtRiskAnswer(Answer):
    kind: HazardKind
    valid_on: date
    status: BulletinStatus
    source: CitationResponse
    level: PlaceLevel
    minimum_level: int
    total: int
    places: list[PlaceHazardResponse]


class EarthquakesAnswer(Answer):
    """`total` counts all that match; `earthquakes` lists the newest."""

    source: CitationResponse
    start: date
    end: date
    total: int
    strongest: EarthquakeResponse | None
    earthquakes: list[EarthquakeResponse]


class HistoryAnswer(Answer):
    """The summary of one H3 cell of about 250 square kilometers. The totals count only the
    days that have data, as many as `days_with_weather`."""

    sources: list[CitationResponse]
    place: str
    cell: str
    start: date
    end: date
    archive_starts: date | None
    days_with_weather: int
    total_precipitation_millimeters: float | None
    rainiest_day: date | None
    minimum_temperature_celsius: float | None
    maximum_temperature_celsius: float | None
    days: list[CellDayResponse]


class SourcesAnswer(Answer):
    sources: list[CitationResponse]
