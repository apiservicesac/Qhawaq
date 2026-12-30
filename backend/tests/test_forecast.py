from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import eccodes
import httpx2
import numpy
import pytest
import zarr

from qhawaq.modules.forecast.forecast_grid import ForecastGrid
from qhawaq.modules.forecast.forecast_store import ForecastStore
from qhawaq.modules.forecast.gfs_service import GfsService
from qhawaq.modules.forecast.gfs_source import GfsSource
from qhawaq.modules.forecast.grib_reader import GribReader
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .agency_server import AgencyServer


class GfsArchive:
    """Every file holds two messages, whose value at each point is its own latitude in kelvin
    and three millimeters of rain more per hour of forecast."""

    def __init__(self) -> None:
        latitudes = numpy.repeat(numpy.arange(90, -90.25, -0.25), ForecastGrid.WORLD_COLUMNS)
        self.latitude_message = self.message(latitudes + 273.15)

    def message(self, values: numpy.ndarray) -> bytes:
        handle = eccodes.codes_grib_new_from_samples("regular_ll_sfc_grib2")
        try:
            for name, value in (
                ("Ni", ForecastGrid.WORLD_COLUMNS),
                ("Nj", ForecastGrid.WORLD_ROWS),
                ("latitudeOfFirstGridPointInDegrees", 90),
                ("latitudeOfLastGridPointInDegrees", -90),
                ("longitudeOfFirstGridPointInDegrees", 0),
                ("longitudeOfLastGridPointInDegrees", 359.75),
                ("iDirectionIncrementInDegrees", 0.25),
                ("jDirectionIncrementInDegrees", 0.25),
                ("bitsPerValue", 16),
            ):
                eccodes.codes_set(handle, name, value)
            eccodes.codes_set_values(handle, values)
            return eccodes.codes_get_message(handle)
        finally:
            eccodes.codes_release(handle)

    def answer(self, request: httpx2.Request) -> httpx2.Response:
        if request.url.path.endswith(".idx"):
            return httpx2.Response(200, text=self.index())
        first = int(request.headers["Range"].removeprefix("bytes=").split("-")[0])
        if first == 0:
            return httpx2.Response(206, content=self.latitude_message)
        hour = int(request.url.path[-3:])
        rain = numpy.full(ForecastGrid.WORLD_ROWS * ForecastGrid.WORLD_COLUMNS, 3.0 * hour)
        return httpx2.Response(206, content=self.message(rain))

    def index(self) -> str:
        names = ("TMP:2 m above ground", "UGRD:10 m above ground", "VGRD:10 m above ground", "HGT:surface")
        lines = [f"{number}:0:d=2026123018:{name}:3 hour fcst:" for number, name in enumerate(names, 1)]
        return "\n".join([*lines, "5:900:d=2026123018:APCP:surface:0-3 hour acc fcst:"])


class TestForecast:
    async def test_stores_a_run_once_with_rain_by_interval(self, tmp_path: Path) -> None:
        server = AgencyServer(GfsArchive().answer)
        parsing = ParsingProcess()
        service = GfsService(server.downloader(), parsing)
        service.HOURS = (3, 6, 9)
        source = GfsSource(service, ForecastStore(tmp_path))

        await source.collect()
        requests = len(server.requests)
        collection = await source.collect()
        await parsing.stop()

        assert len(server.requests) == requests + 1
        location = ForecastStore(tmp_path).location(collection.data_time or datetime.now(UTC))
        run = zarr.open_group(location, mode="r")
        temperature = numpy.asarray(run["temperature_celsius"])
        latitudes = numpy.asarray(run["latitude"])
        assert temperature.shape == (3, latitudes.size, numpy.asarray(run["longitude"]).size)
        assert numpy.allclose(temperature, latitudes[None, :, None], atol=0.01)
        assert numpy.allclose(numpy.asarray(run["precipitation_millimeters"]), 9, atol=0.01)
        assert [path.name for path in tmp_path.iterdir()] == [location.name]

    def test_refuses_a_damaged_message(self) -> None:
        with pytest.raises(SourceDataError):
            GribReader.read(b"GRIB cut in half")
