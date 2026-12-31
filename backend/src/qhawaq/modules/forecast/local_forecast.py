from __future__ import annotations

import numpy

from .constants import CELSIUS_LOST_PER_METER
from .forecast_grid import ForecastGrid
from .forecast_run import ForecastRun


class LocalForecast:
    """A run read at some points, in columns, for each of its steps, in rows. The temperature
    is moved from the altitude of the model's terrain, which flattens the Andes, to the real
    one of each point."""

    def __init__(
        self, run: ForecastRun, latitudes: numpy.ndarray, longitudes: numpy.ndarray, altitudes: numpy.ndarray
    ) -> None:
        self.latitudes = latitudes
        self.longitudes = longitudes
        higher = altitudes - self.at_points(run.altitude_meters)
        self.temperature_celsius = self.at_points(run.temperature_celsius) - higher * CELSIUS_LOST_PER_METER
        self.precipitation_millimeters = self.at_points(run.precipitation_millimeters)
        east = self.at_points(run.wind_east_meters_per_second)
        north = self.at_points(run.wind_north_meters_per_second)
        self.wind_meters_per_second = numpy.hypot(east, north)
        self.wind_from_degrees = (270 - numpy.degrees(numpy.arctan2(north, east))) % 360

    def at_points(self, values: numpy.ndarray) -> numpy.ndarray:
        """Each point weighs the four of the grid around it by how near they are."""
        rows, columns = ForecastGrid.positions(self.latitudes, self.longitudes)
        top, left = numpy.floor(rows).astype(int), numpy.floor(columns).astype(int)
        down, right = rows - top, columns - left
        upper = values[..., top, left] * (1 - right) + values[..., top, left + 1] * right
        lower = values[..., top + 1, left] * (1 - right) + values[..., top + 1, left + 1] * right
        return upper * (1 - down) + lower * down
