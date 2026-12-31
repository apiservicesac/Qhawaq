from __future__ import annotations

from datetime import date, datetime

from qhawaq.modules.earthquakes.found_earthquake import FoundEarthquake
from qhawaq.modules.hazards.point_hazard import PointHazard
from qhawaq.modules.satellite.found_event import FoundEvent
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.shared.constants import PERU_ZONE

from .event_kind import EventKind
from .schemas import PlaceEventResponse


class EventTeller:
    """Tells what each source knows in the same shape."""

    @staticmethod
    def hazard(hazard: PointHazard, source: CitationResponse) -> PlaceEventResponse:
        same_day = hazard.collected_at.astimezone(PERU_ZONE).date() == hazard.valid_on
        return PlaceEventResponse(
            kind=EventKind(hazard.kind),
            at=hazard.collected_at if same_day else None,
            read_at=hazard.collected_at,
            source=source,
            url=source.url,
            level=hazard.level,
            label=hazard.label,
            description=hazard.description,
            advice=hazard.advice,
        )

    @staticmethod
    def earthquake(earthquake: FoundEarthquake, source: CitationResponse) -> PlaceEventResponse:
        return PlaceEventResponse(
            kind=EventKind.EARTHQUAKE,
            at=earthquake.occurred_at,
            read_at=None,
            source=source,
            url=source.url,
            label=earthquake.reference,
            description=earthquake.intensity,
            magnitude=earthquake.magnitude,
            depth_kilometers=earthquake.depth_kilometers,
            distance_kilometers=earthquake.distance_kilometers,
        )

    @staticmethod
    def natural_event(event: FoundEvent, source: CitationResponse) -> PlaceEventResponse:
        return PlaceEventResponse(
            kind=EventKind.NATURAL_EVENT,
            at=event.started_at,
            read_at=None,
            source=source,
            url=event.url,
            label=event.category,
            description=event.title,
            distance_kilometers=event.distance_kilometers,
        )

    @staticmethod
    def heavy_rain(issued_at: datetime, day: date, millimeters: float, source: CitationResponse) -> PlaceEventResponse:
        return PlaceEventResponse(
            kind=EventKind.HEAVY_RAIN,
            at=issued_at,
            read_at=None,
            source=source,
            url=source.url,
            precipitation_millimeters=round(millimeters, 1),
            expected_on=day,
        )
