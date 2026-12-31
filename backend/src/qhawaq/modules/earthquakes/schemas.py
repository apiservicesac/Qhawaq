from __future__ import annotations

from datetime import datetime

from dooservice_kernel.http import Response

from .seismic_agency import SeismicAgency


class EarthquakeResponse(Response):
    agency: SeismicAgency
    code: str
    occurred_at: datetime
    latitude: float
    longitude: float
    depth_kilometers: float | None
    magnitude: float | None
    reference: str
    intensity: str


class NearbyEarthquakeResponse(EarthquakeResponse):
    distance_kilometers: float
