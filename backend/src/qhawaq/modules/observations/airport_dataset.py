from __future__ import annotations

from datetime import date, timedelta

import pyarrow
from shapely import to_wkb

from qhawaq.modules.archive.daily_dataset import DailyDataset

from .repository import ObservationRepository


class AirportDataset(DailyDataset):
    name = "airport_observations"
    geometry = "location"
    kept_in_database = timedelta(days=30)

    def __init__(self, observations: ObservationRepository) -> None:
        self.observations = observations

    async def days(self) -> list[date]:
        return await self.observations.airport_days()

    async def read(self, day: date) -> pyarrow.Table:
        rows = [
            {
                "airport": observation.airport,
                "airport_name": observation.airport_name,
                "observed_at": observation.observed_at,
                "altitude_meters": observation.altitude_meters,
                "temperature_celsius": observation.temperature_celsius,
                "wind_knots": observation.wind_knots,
                "wind_direction_degrees": observation.wind_direction_degrees,
                "report": observation.report,
                "location": to_wkb(observation.location),
            }
            for observation in await self.observations.airports_of_day(day)
        ]
        schema = pyarrow.schema(
            {
                "airport": pyarrow.string(),
                "airport_name": pyarrow.string(),
                "observed_at": pyarrow.timestamp("us", "UTC"),
                "altitude_meters": pyarrow.float64(),
                "temperature_celsius": pyarrow.float64(),
                "wind_knots": pyarrow.float64(),
                "wind_direction_degrees": pyarrow.int16(),
                "report": pyarrow.string(),
                "location": pyarrow.binary(),
            }
        )
        return pyarrow.Table.from_pylist(rows, schema)

    async def delete(self, day: date) -> None:
        await self.observations.delete_airport_day(day)
