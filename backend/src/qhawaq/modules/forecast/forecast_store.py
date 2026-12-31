from __future__ import annotations

import asyncio
from datetime import UTC, datetime
from functools import partial
from pathlib import Path

import numpy
import zarr

from qhawaq.modules.archive.archive_storage import ArchiveStorage

from .constants import CELLS_PER_CHUNK
from .forecast_grid import ForecastGrid
from .forecast_run import ForecastRun


class ForecastStore:
    """Keeps each run in its own Zarr group."""

    def __init__(self, storage: ArchiveStorage) -> None:
        self.storage = storage

    def name_of(self, issued_at: datetime) -> str:
        return f"forecasts/gfs_{issued_at:%Y%m%dT%H}Z.zarr"

    def holds(self, issued_at: datetime) -> bool:
        return self.storage.holds(self.name_of(issued_at))

    async def save(self, run: ForecastRun) -> None:
        await asyncio.to_thread(self.storage.save, self.name_of(run.issued_at), partial(self.write, run))

    async def read(self, issued_at: datetime) -> ForecastRun:
        return await asyncio.to_thread(self.load, issued_at)

    def latest(self) -> datetime | None:
        names = self.storage.names("forecasts/gfs_*.zarr")
        return datetime.strptime(names[-1], "forecasts/gfs_%Y%m%dT%HZ.zarr").replace(tzinfo=UTC) if names else None

    def write(self, run: ForecastRun, location: Path) -> None:
        group = zarr.open_group(location, mode="w")
        group.attrs["model"] = "NOAA GFS 0.25"
        group.attrs["issued_at"] = run.issued_at.isoformat()
        chunks = (len(run.hours), CELLS_PER_CHUNK, CELLS_PER_CHUNK)
        group.create_array("hour", data=numpy.array(run.hours, dtype=numpy.int16))
        group.create_array("latitude", data=ForecastGrid.latitudes())
        group.create_array("longitude", data=ForecastGrid.longitudes())
        group.create_array("altitude_meters", data=run.altitude_meters)
        group.create_array("temperature_celsius", data=run.temperature_celsius, chunks=chunks)
        group.create_array("wind_east_meters_per_second", data=run.wind_east_meters_per_second, chunks=chunks)
        group.create_array("wind_north_meters_per_second", data=run.wind_north_meters_per_second, chunks=chunks)
        group.create_array("precipitation_millimeters", data=run.precipitation_millimeters, chunks=chunks)

    def load(self, issued_at: datetime) -> ForecastRun:
        group = zarr.open_group(self.storage.path(self.name_of(issued_at)), mode="r")
        return ForecastRun(
            issued_at=issued_at,
            hours=numpy.asarray(group["hour"]).tolist(),
            temperature_celsius=numpy.asarray(group["temperature_celsius"]),
            wind_east_meters_per_second=numpy.asarray(group["wind_east_meters_per_second"]),
            wind_north_meters_per_second=numpy.asarray(group["wind_north_meters_per_second"]),
            precipitation_millimeters=numpy.asarray(group["precipitation_millimeters"]),
            altitude_meters=numpy.asarray(group["altitude_meters"]),
        )
