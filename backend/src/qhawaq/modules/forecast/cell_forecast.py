from __future__ import annotations

from collections import defaultdict
from collections.abc import Sequence
from datetime import date, timedelta

import h3
import numpy
import pyarrow

from qhawaq.modules.places.territory_cell import TerritoryCell
from qhawaq.shared.constants import PERU_ZONE

from .constants import HOURS_PER_STEP
from .forecast_run import ForecastRun
from .local_forecast import LocalForecast


class CellForecast:
    """What a run says of each cell and whole day."""

    def __init__(self, run: ForecastRun, cells: Sequence[TerritoryCell]) -> None:
        self.run = run
        self.cells = [cell.cell for cell in cells]
        centers = numpy.array([h3.cell_to_latlng(cell) for cell in self.cells])
        altitudes = numpy.array([cell.altitude_meters for cell in cells])
        self.local = LocalForecast(run, centers[:, 0], centers[:, 1], altitudes)

    def table(self) -> pyarrow.Table:
        return pyarrow.concat_tables(
            pyarrow.table(
                {
                    "cell": self.cells,
                    "day": [day] * len(self.cells),
                    "minimum_temperature_celsius": self.local.temperature_celsius[steps].min(axis=0),
                    "maximum_temperature_celsius": self.local.temperature_celsius[steps].max(axis=0),
                    "precipitation_millimeters": self.local.precipitation_millimeters[steps].sum(axis=0),
                    "maximum_wind_meters_per_second": self.local.wind_meters_per_second[steps].max(axis=0),
                }
            )
            for day, steps in self.whole_days().items()
        )

    def whole_days(self) -> dict[date, list[int]]:
        """The steps of each day in Peru, without the days the run covers only in part."""
        steps: defaultdict[date, list[int]] = defaultdict(list)
        for position, hour in enumerate(self.run.hours):
            steps[(self.run.issued_at + timedelta(hours=hour)).astimezone(PERU_ZONE).date()].append(position)
        return {day: positions for day, positions in steps.items() if len(positions) * HOURS_PER_STEP == 24}
