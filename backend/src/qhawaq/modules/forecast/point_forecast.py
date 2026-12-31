from __future__ import annotations

from datetime import datetime, timedelta

import msgspec
import numpy
from shapely import Point

from qhawaq.shared.constants import PERU_ZONE

from .forecast_run import ForecastRun
from .forecast_step import ForecastStep
from .local_forecast import LocalForecast


class PointForecast(msgspec.Struct, frozen=True):
    issued_at: datetime
    steps: list[ForecastStep]

    @classmethod
    def of(cls, run: ForecastRun, point: Point, altitude: float, since: datetime) -> PointForecast:
        """Without the steps that are already over."""
        local = LocalForecast(run, numpy.array([point.y]), numpy.array([point.x]), numpy.array([altitude]))
        times = [(run.issued_at + timedelta(hours=hour)).astimezone(PERU_ZONE) for hour in run.hours]
        return cls(
            issued_at=run.issued_at,
            steps=[
                ForecastStep(
                    time=time,
                    temperature_celsius=round(float(local.temperature_celsius[row, 0]), 1),
                    precipitation_millimeters=round(float(local.precipitation_millimeters[row, 0]), 1),
                    wind_meters_per_second=round(float(local.wind_meters_per_second[row, 0]), 1),
                    wind_from_degrees=round(float(local.wind_from_degrees[row, 0])) % 360,
                )
                for row, time in enumerate(times)
                if time > since
            ],
        )
