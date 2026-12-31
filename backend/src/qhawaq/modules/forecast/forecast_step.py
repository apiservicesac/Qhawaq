from __future__ import annotations

from datetime import datetime

import msgspec


class ForecastStep(msgspec.Struct, frozen=True):
    """Rain is what falls in the three hours that end at `time`."""

    time: datetime
    temperature_celsius: float
    precipitation_millimeters: float
    wind_meters_per_second: float
    wind_from_degrees: int
