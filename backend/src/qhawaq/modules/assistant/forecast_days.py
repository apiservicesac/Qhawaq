from __future__ import annotations

from itertools import groupby

from qhawaq.modules.forecast.constants import HOURS_PER_STEP
from qhawaq.modules.lookup.schemas import ForecastResponse
from qhawaq.shared.constants import PERU_ZONE

from .schemas import ForecastAnswer, ForecastDayResponse


class ForecastDays:
    """The forecast of a point by days in Peru, which is how people ask for it."""

    @staticmethod
    def summarize(forecast: ForecastResponse) -> ForecastAnswer:
        by_day = groupby(forecast.steps, lambda step: step.time.astimezone(PERU_ZONE).date())
        days = [(day, list(steps)) for day, steps in by_day]
        return ForecastAnswer(
            source=forecast.source,
            issued_at=forecast.issued_at,
            days=[
                ForecastDayResponse(
                    day=day,
                    whole_day=len(steps) == 24 // HOURS_PER_STEP,
                    minimum_temperature_celsius=min(step.temperature_celsius for step in steps),
                    maximum_temperature_celsius=max(step.temperature_celsius for step in steps),
                    precipitation_millimeters=round(sum(step.precipitation_millimeters for step in steps), 1),
                    maximum_wind_kilometers_per_hour=round(max(step.wind_meters_per_second for step in steps) * 3.6, 1),
                )
                for day, steps in days
            ],
        )
