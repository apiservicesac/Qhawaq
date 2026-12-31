from __future__ import annotations

from datetime import date, timedelta

import pyarrow
from shapely import to_wkb

from qhawaq.modules.archive.daily_dataset import DailyDataset

from .repository import EarthquakeRepository


class EarthquakeDataset(DailyDataset):
    name = "earthquakes"
    geometry = "location"
    kept_in_database = timedelta(days=366)

    def __init__(self, earthquakes: EarthquakeRepository) -> None:
        self.earthquakes = earthquakes

    async def days(self) -> list[date]:
        return await self.earthquakes.days()

    async def read(self, day: date) -> pyarrow.Table:
        rows = [
            {
                "agency": earthquake.agency.value,
                "code": earthquake.code,
                "occurred_at": earthquake.occurred_at,
                "depth_kilometers": earthquake.depth_kilometers,
                "magnitude": earthquake.magnitude,
                "reference": earthquake.reference,
                "intensity": earthquake.intensity,
                "location": to_wkb(earthquake.location),
            }
            for earthquake in await self.earthquakes.of_day(day)
        ]
        schema = pyarrow.schema(
            {
                "agency": pyarrow.string(),
                "code": pyarrow.string(),
                "occurred_at": pyarrow.timestamp("us", "UTC"),
                "depth_kilometers": pyarrow.float64(),
                "magnitude": pyarrow.float64(),
                "reference": pyarrow.string(),
                "intensity": pyarrow.string(),
                "location": pyarrow.binary(),
            }
        )
        return pyarrow.Table.from_pylist(rows, schema)

    async def delete(self, day: date) -> None:
        await self.earthquakes.delete_day(day)
