from __future__ import annotations

from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import eccodes
import h3
import httpx2
import numpy
import pytest

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.forecast.cell_forecast import CellForecast
from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.forecast.constants import FORECAST_HOURS, WORLD_COLUMNS, WORLD_ROWS
from qhawaq.modules.forecast.forecast_grid import ForecastGrid
from qhawaq.modules.forecast.forecast_run import ForecastRun
from qhawaq.modules.forecast.forecast_store import ForecastStore
from qhawaq.modules.forecast.gfs_service import GfsService
from qhawaq.modules.forecast.gfs_source import GfsSource
from qhawaq.modules.forecast.grib_reader import GribReader
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.places.territory_cell import TerritoryCell
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase


class GfsArchive:
    """Every file holds two messages, whose value at each point is its own latitude in kelvin
    and three millimeters of rain more per hour of forecast."""

    def __init__(self) -> None:
        latitudes = numpy.repeat(numpy.arange(90, -90.25, -0.25), WORLD_COLUMNS)
        self.latitude_message = self.message(latitudes + 273.15)

    def message(self, values: numpy.ndarray) -> bytes:
        handle = eccodes.codes_grib_new_from_samples("regular_ll_sfc_grib2")
        try:
            for name, value in (
                ("Ni", WORLD_COLUMNS),
                ("Nj", WORLD_ROWS),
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
        rain = numpy.full(WORLD_ROWS * WORLD_COLUMNS, 3.0 * hour)
        return httpx2.Response(206, content=self.message(rain))

    def index(self) -> str:
        names = ("TMP:2 m above ground", "UGRD:10 m above ground", "VGRD:10 m above ground", "HGT:surface")
        lines = [f"{number}:0:d=2026123018:{name}:3 hour fcst:" for number, name in enumerate(names, 1)]
        return "\n".join([*lines, "5:900:d=2026123018:APCP:surface:0-3 hour acc fcst:"])


class TestForecast:
    async def test_a_run_is_downloaded_once_and_summarized_by_cell(self, tmp_path: Path) -> None:
        server = AgencyServer(GfsArchive().answer)
        parsing = ParsingProcess()
        storage = ArchiveStorage(tmp_path)
        store = ForecastStore(storage)
        archive = TableArchive(storage)
        summaries = CellForecastArchive(archive)
        service = GfsService(server.downloader(), parsing, hours=range(3, 49, 3))
        async with MigratedDatabase():
            await CellRepository().replace([TerritoryCell(h3.latlng_to_cell(-13.5, -72, 5), 3000)])
            source = GfsSource(service, store, summaries, CellRepository())
            await source.collect()
            requests = len(server.requests)
            collection = await source.collect()
        await parsing.stop()

        assert len(server.requests) == requests + 1
        issued_at = collection.data_time or datetime.now(UTC)
        run = await store.read(issued_at)
        assert run.temperature_celsius.shape == (16, 83, 61)
        assert numpy.allclose(run.temperature_celsius, ForecastGrid.latitudes()[None, :, None], atol=0.01)
        assert numpy.allclose(run.precipitation_millimeters, 9, atol=0.01)
        assert summaries.holds(issued_at)
        assert storage.names("**/*.incomplete") == []

    def test_a_day_in_peru_is_summarized_at_the_real_altitude(self) -> None:
        shape = (56, 83, 61)
        rising = numpy.arange(56, dtype=float)[:, None, None]
        run = ForecastRun(
            issued_at=datetime(2026, 12, 30, 18, tzinfo=UTC),
            hours=list(FORECAST_HOURS),
            temperature_celsius=numpy.broadcast_to(rising, shape),
            wind_east_meters_per_second=numpy.full(shape, 3.0),
            wind_north_meters_per_second=numpy.full(shape, 4.0),
            precipitation_millimeters=numpy.full(shape, 2.0),
            altitude_meters=numpy.full(shape[1:], 1000.0),
        )
        cell = h3.latlng_to_cell(-13.5, -72, 5)

        rows = CellForecast(run, [TerritoryCell(cell, 3000)]).table().to_pylist()

        assert [row["day"] for row in rows] == [date(2026, 12, 31) + timedelta(days=days) for days in range(6)]
        first = rows[0]
        assert first["minimum_temperature_celsius"] == pytest.approx(3 - 13)
        assert first["maximum_temperature_celsius"] == pytest.approx(10 - 13)
        assert first["precipitation_millimeters"] == pytest.approx(16)
        assert first["maximum_wind_meters_per_second"] == pytest.approx(5)

    def test_refuses_a_damaged_message(self) -> None:
        with pytest.raises(SourceDataError):
            GribReader.read(b"GRIB cut in half")
