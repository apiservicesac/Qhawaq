from __future__ import annotations

import asyncio
from datetime import timedelta

import numpy

from qhawaq.modules.sources.schemas import CitationResponse

from .constants import GRID_STEP, NORTH_LATITUDE, WEST_LONGITUDE
from .errors import NoForecastError
from .forecast_field import ForecastField
from .forecast_run import ForecastRun
from .latest_forecast import LatestForecast
from .schemas import ForecastFieldResponse


class FieldReader:
    """One field of the last run over the whole country."""

    def __init__(self, forecast: LatestForecast) -> None:
        self.forecast = forecast

    async def read(self, field: ForecastField, source: CitationResponse) -> bytes:
        run = await self.forecast.get()
        if run is None:
            raise NoForecastError("No forecast has been collected yet")
        return await asyncio.to_thread(self.encode, run, field, source)

    def encode(self, run: ForecastRun, field: ForecastField, source: CitationResponse) -> bytes:
        rows, columns = run.altitude_meters.shape
        answer = ForecastFieldResponse(
            field=field,
            source=source,
            issued_at=run.issued_at,
            north=NORTH_LATITUDE,
            west=WEST_LONGITUDE,
            step_degrees=GRID_STEP,
            rows=rows,
            columns=columns,
            altitudes_meters=run.altitude_meters.round().astype(int).ravel().tolist(),
            times=[run.issued_at + timedelta(hours=hours) for hours in run.hours],
            values={name: self.flat(grids) for name, grids in self.grids(run, field).items()},
        )
        return answer.model_dump_json().encode()

    @staticmethod
    def grids(run: ForecastRun, field: ForecastField) -> dict[str, numpy.ndarray]:
        match field:
            case ForecastField.TEMPERATURE:
                return {"celsius": run.temperature_celsius}
            case ForecastField.PRECIPITATION:
                return {"millimeters": run.precipitation_millimeters}
            case ForecastField.WIND:
                return {
                    "east_meters_per_second": run.wind_east_meters_per_second,
                    "north_meters_per_second": run.wind_north_meters_per_second,
                }

    @staticmethod
    def flat(grids: numpy.ndarray) -> list[list[float]]:
        return grids.astype(numpy.float64).round(1).reshape(len(grids), -1).tolist()
