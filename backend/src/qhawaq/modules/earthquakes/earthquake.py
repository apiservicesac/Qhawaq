from __future__ import annotations

from datetime import datetime

import msgspec
from shapely import Point

from .seismic_agency import SeismicAgency


class Earthquake(msgspec.Struct, frozen=True):
    agency: SeismicAgency
    code: str
    occurred_at: datetime
    location: Point
    depth_kilometers: float | None
    magnitude: float | None
    reference: str
    intensity: str = ""
