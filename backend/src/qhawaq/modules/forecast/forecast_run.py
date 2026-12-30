from __future__ import annotations

from datetime import datetime

import msgspec
import numpy


class ForecastRun(msgspec.Struct, frozen=True):
    """A whole run over Peru. The arrays go by hour, latitude and longitude; altitude, the
    model's own terrain, by latitude and longitude."""

    issued_at: datetime
    hours: list[int]
    temperature_celsius: numpy.ndarray
    wind_east_meters_per_second: numpy.ndarray
    wind_north_meters_per_second: numpy.ndarray
    precipitation_millimeters: numpy.ndarray
    altitude_meters: numpy.ndarray
