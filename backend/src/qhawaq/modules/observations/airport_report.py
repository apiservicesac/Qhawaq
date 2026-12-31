from __future__ import annotations

import msgspec

from .constants import AIRPORT_COLUMNS


class AirportReport(msgspec.Struct, frozen=True, rename=AIRPORT_COLUMNS):
    """A METAR as the Aviation Weather Center answers it. A changing wind has the direction
    `VRB` in place of degrees."""

    airport: str
    observed_seconds: int
    latitude: float
    longitude: float
    altitude: float
    report: str
    airport_name: str = ""
    temperature: float | None = None
    wind_speed: float | None = None
    wind_direction: int | str | None = None
