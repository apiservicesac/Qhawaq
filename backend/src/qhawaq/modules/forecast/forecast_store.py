from __future__ import annotations

import asyncio
from datetime import datetime
from pathlib import Path
import shutil

import numpy
import zarr

from .forecast_grid import ForecastGrid
from .forecast_run import ForecastRun


class ForecastStore:
    """Keeps each run in its own Zarr group. A run appears in its place only once complete."""

    CELLS_PER_CHUNK = 16
    TEMPORARY_SUFFIX = ".incomplete"

    def __init__(self, directory: Path) -> None:
        self.directory = directory

    def location(self, issued_at: datetime) -> Path:
        return self.directory / f"gfs_{issued_at:%Y%m%dT%H}Z.zarr"

    def holds(self, issued_at: datetime) -> bool:
        return self.location(issued_at).is_dir()

    async def save(self, run: ForecastRun) -> None:
        await asyncio.to_thread(self.write, run)

    def write(self, run: ForecastRun) -> None:
        location = self.location(run.issued_at)
        temporary = location.with_suffix(self.TEMPORARY_SUFFIX)
        shutil.rmtree(temporary, ignore_errors=True)
        group = zarr.open_group(temporary, mode="w")
        group.attrs["model"] = "NOAA GFS 0.25"
        group.attrs["issued_at"] = run.issued_at.isoformat()
        chunks = (len(run.hours), self.CELLS_PER_CHUNK, self.CELLS_PER_CHUNK)
        group.create_array("hour", data=numpy.array(run.hours, dtype=numpy.int16))
        group.create_array("latitude", data=ForecastGrid.latitudes())
        group.create_array("longitude", data=ForecastGrid.longitudes())
        group.create_array("altitude_meters", data=run.altitude_meters)
        group.create_array("temperature_celsius", data=run.temperature_celsius, chunks=chunks)
        group.create_array("wind_east_meters_per_second", data=run.wind_east_meters_per_second, chunks=chunks)
        group.create_array("wind_north_meters_per_second", data=run.wind_north_meters_per_second, chunks=chunks)
        group.create_array("precipitation_millimeters", data=run.precipitation_millimeters, chunks=chunks)
        temporary.rename(location)
