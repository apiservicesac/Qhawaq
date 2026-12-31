from __future__ import annotations

from collections import defaultdict
from collections.abc import Sequence
from datetime import date, timedelta

import h3
import numpy
import pyarrow

from qhawaq.modules.places.territory_cell import TerritoryCell
from qhawaq.shared.constants import PERU_ZONE

from .constants import CELSIUS_LOST_PER_METER, HOURS_PER_STEP
from .forecast_grid import ForecastGrid
from .forecast_run import ForecastRun


class CellForecast:
    """What a run says of each cell and day. The temperature is moved from the altitude of the
    model's terrain, which flattens the Andes, to the real one of the cell."""

    def __init__(self, run: ForecastRun, cells: Sequence[TerritoryCell]) -> None:
        self.run = run
        self.cells = cells
        centers = numpy.array([h3.cell_to_latlng(cell.cell) for cell in cells])
        self.latitudes, self.longitudes = centers[:, 0], centers[:, 1]

    def table(self) -> pyarrow.Table:
        temperature = self.adjusted_temperature()
        rain = self.at_cells(self.run.precipitation_millimeters)
        wind = numpy.hypot(
            self.at_cells(self.run.wind_east_meters_per_second), self.at_cells(self.run.wind_north_meters_per_second)
        )
        names = [cell.cell for cell in self.cells]
        return pyarrow.concat_tables(
            pyarrow.table(
                {
                    "cell": names,
                    "day": [day] * len(names),
                    "minimum_temperature_celsius": temperature[steps].min(axis=0),
                    "maximum_temperature_celsius": temperature[steps].max(axis=0),
                    "precipitation_millimeters": rain[steps].sum(axis=0),
                    "maximum_wind_meters_per_second": wind[steps].max(axis=0),
                }
            )
            for day, steps in self.whole_days().items()
        )

    def adjusted_temperature(self) -> numpy.ndarray:
        real_altitudes = numpy.array([cell.altitude_meters for cell in self.cells])
        higher = real_altitudes - self.at_cells(self.run.altitude_meters)
        return self.at_cells(self.run.temperature_celsius) - higher * CELSIUS_LOST_PER_METER

    def whole_days(self) -> dict[date, list[int]]:
        """The steps of each day in Peru, without the days the run covers only in part."""
        steps: defaultdict[date, list[int]] = defaultdict(list)
        for position, hour in enumerate(self.run.hours):
            steps[(self.run.issued_at + timedelta(hours=hour)).astimezone(PERU_ZONE).date()].append(position)
        return {day: positions for day, positions in steps.items() if len(positions) * HOURS_PER_STEP == 24}

    def at_cells(self, values: numpy.ndarray) -> numpy.ndarray:
        """Each cell weighs the four grid points around its center by how near they are."""
        rows, columns = ForecastGrid.positions(self.latitudes, self.longitudes)
        top, left = numpy.floor(rows).astype(int), numpy.floor(columns).astype(int)
        down, right = rows - top, columns - left
        upper = values[..., top, left] * (1 - right) + values[..., top, left + 1] * right
        lower = values[..., top + 1, left] * (1 - right) + values[..., top + 1, left + 1] * right
        return upper * (1 - down) + lower * down
