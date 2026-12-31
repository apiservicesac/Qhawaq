from __future__ import annotations

from datetime import datetime

import msgspec

from .seismic_agency import SeismicAgency


class FoundEarthquake(msgspec.Struct, frozen=True):
    agency: SeismicAgency
    code: str
    occurred_at: datetime
    latitude: float
    longitude: float
    depth_kilometers: float | None
    magnitude: float | None
    reference: str
    intensity: str
    distance_kilometers: float | None = None
