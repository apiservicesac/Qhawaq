from __future__ import annotations

from collections import defaultdict
from datetime import date, timedelta

import h3
import pyarrow

from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.earthquakes.seismic_agency import SeismicAgency
from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.hazards.cell_level_archive import CellLevelArchive
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.places.constants import CELL_RESOLUTION
from qhawaq.shared.peru_time import PeruTime

from .constants import DAYS_AHEAD, DAYS_BEFORE


class DailySummary:
    """One file a day with everything known of each cell. An empty value means there is no
    data; a level of 0, that the agency gives none there."""

    def __init__(
        self,
        archive: TableArchive,
        cells: CellRepository,
        forecasts: CellForecastArchive,
        levels: CellLevelArchive,
        earthquakes: EarthquakeRepository,
    ) -> None:
        self.archive = archive
        self.cells = cells
        self.forecasts = forecasts
        self.levels = levels
        self.earthquakes = earthquakes

    async def write_recent(self) -> None:
        cells = [cell.cell for cell in await self.cells.all()]
        if not cells:
            return
        for distance in range(-DAYS_BEFORE, DAYS_AHEAD + 1):
            day = PeruTime.today() + timedelta(days=distance)
            await self.archive.save(f"cells/day={day}/cells.parquet", await self.table(day, cells))

    async def table(self, day: date, cells: list[str]) -> pyarrow.Table:
        columns: dict[str, pyarrow.Array] = {"cell": pyarrow.array(cells)}
        columns |= await self.forecast_columns(day, cells)
        for kind in (HazardKind.RIVER_FLOOD, HazardKind.GULLY, HazardKind.WILDFIRE):
            levels = await self.levels.levels(kind, day) or {}
            columns[f"{kind}_level"] = pyarrow.array([levels.get(cell) for cell in cells], pyarrow.int16())
        columns |= await self.earthquake_columns(day, cells)
        return pyarrow.table(columns)

    async def forecast_columns(self, day: date, cells: list[str]) -> dict[str, pyarrow.Array]:
        table = await self.forecasts.of_day(day)
        rows = {row["cell"]: row for row in table.to_pylist()} if table else {}
        return {
            name: pyarrow.array([rows.get(cell, {}).get(name) for cell in cells], pyarrow.float32())
            for name in (
                "minimum_temperature_celsius",
                "maximum_temperature_celsius",
                "precipitation_millimeters",
                "maximum_wind_meters_per_second",
            )
        }

    async def earthquake_columns(self, day: date, cells: list[str]) -> dict[str, pyarrow.Array]:
        magnitudes: defaultdict[str, list[float]] = defaultdict(list)
        for earthquake in await self.earthquakes.of_day(day):
            if earthquake.agency == SeismicAgency.IGP:
                epicenter = earthquake.location.centroid
                cell = h3.latlng_to_cell(epicenter.y, epicenter.x, CELL_RESOLUTION)
                magnitudes[cell].append(earthquake.magnitude or 0)
        has_happened = day <= PeruTime.today()
        return {
            "earthquakes": pyarrow.array(
                [len(magnitudes[cell]) if has_happened else None for cell in cells], pyarrow.int16()
            ),
            "largest_magnitude": pyarrow.array(
                [max(magnitudes[cell], default=None) for cell in cells], pyarrow.float64()
            ),
        }
