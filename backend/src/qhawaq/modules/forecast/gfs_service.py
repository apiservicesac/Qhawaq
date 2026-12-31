from __future__ import annotations

import asyncio
from collections.abc import Sequence
from datetime import datetime

import numpy

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .constants import (
    CYCLES_SEARCHED,
    FORECAST_HOURS,
    GFS_ADDRESS,
    HOURLY_VARIABLES,
    SIMULTANEOUS_HOURS,
    ZERO_CELSIUS_IN_KELVIN,
)
from .forecast_cycle import ForecastCycle
from .forecast_run import ForecastRun
from .forecast_variable import ForecastVariable
from .gfs_index import GfsIndex
from .grib_reader import GribReader


class GfsService:
    """NOAA's open archive of the GFS. Of each file, half a gigabyte, it reads only the bytes
    of the variables it needs."""

    def __init__(self, downloader: Downloader, parsing: ParsingProcess, hours: Sequence[int] = FORECAST_HOURS) -> None:
        self.downloader = downloader
        self.parsing = parsing
        self.hours = hours

    async def latest_complete_cycle(self, now: datetime) -> ForecastCycle | None:
        for cycle in ForecastCycle.recent(now, CYCLES_SEARCHED):
            if await self.downloader.exists(f"{self.address(cycle, self.hours[-1])}.idx"):
                return cycle
        return None

    async def read(self, cycle: ForecastCycle) -> ForecastRun:
        turns = asyncio.Semaphore(SIMULTANEOUS_HOURS)
        async with asyncio.TaskGroup() as group:
            altitude = group.create_task(self.read_hour(cycle, self.hours[0], (ForecastVariable.ALTITUDE,), turns))
            hours = [group.create_task(self.read_hour(cycle, hour, HOURLY_VARIABLES, turns)) for hour in self.hours]
        temperature, wind_east, wind_north, precipitation = numpy.stack([hour.result() for hour in hours], axis=1)
        return ForecastRun(
            issued_at=cycle.issued_at,
            hours=list(self.hours),
            temperature_celsius=temperature - ZERO_CELSIUS_IN_KELVIN,
            wind_east_meters_per_second=wind_east,
            wind_north_meters_per_second=wind_north,
            precipitation_millimeters=self.by_interval(precipitation),
            altitude_meters=altitude.result()[0],
        )

    async def read_hour(
        self, cycle: ForecastCycle, hour: int, variables: Sequence[ForecastVariable], turns: asyncio.Semaphore
    ) -> numpy.ndarray:
        address = self.address(cycle, hour)
        async with turns:
            index = GfsIndex(await self.downloader.read(f"{address}.idx"))
            messages = [await self.downloader.read_range(address, index.byte_range(variable)) for variable in variables]
            return numpy.stack([await self.parsing.run(GribReader.read, message) for message in messages])

    def by_interval(self, accumulated: numpy.ndarray) -> numpy.ndarray:
        """Rain between one hour and the next, from the total since the start of the run."""
        return numpy.clip(numpy.diff(accumulated, axis=0, prepend=0), 0, None)

    def address(self, cycle: ForecastCycle, hour: int) -> str:
        issued = cycle.issued_at
        return f"{GFS_ADDRESS}/gfs.{issued:%Y%m%d}/{issued:%H}/atmos/gfs.t{issued:%H}z.pgrb2.0p25.f{hour:03d}"
