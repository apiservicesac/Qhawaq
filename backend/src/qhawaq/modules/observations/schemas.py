from __future__ import annotations

from datetime import datetime

from dooservice_kernel.http import Response


class AirportResponse(Response):
    airport: str
    airport_name: str
    observed_at: datetime
    latitude: float
    longitude: float
    altitude_meters: float
    temperature_celsius: float | None
    wind_knots: float | None
    wind_direction_degrees: int | None
    report: str


class StationResponse(Response):
    code: str
    name: str
    category: str
    latitude: float
    longitude: float
    altitude_meters: float | None
    department: str
    province: str
    district: str
