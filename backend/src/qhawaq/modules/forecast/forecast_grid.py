from __future__ import annotations

import numpy

from .constants import (
    EAST_LONGITUDE,
    GRID_STEP,
    NORTH_LATITUDE,
    SOUTH_LATITUDE,
    WEST_LONGITUDE,
    WORLD_COLUMNS,
    WORLD_ROWS,
)


class ForecastGrid:
    """The cells of the GFS that cover Peru."""

    @staticmethod
    def latitudes() -> numpy.ndarray:
        return numpy.arange(NORTH_LATITUDE, SOUTH_LATITUDE - GRID_STEP / 2, -GRID_STEP)

    @staticmethod
    def longitudes() -> numpy.ndarray:
        return numpy.arange(WEST_LONGITUDE, EAST_LONGITUDE + GRID_STEP / 2, GRID_STEP)

    @classmethod
    def crop(cls, world: numpy.ndarray) -> numpy.ndarray:
        """The world grid runs from the north pole south and from Greenwich east."""
        rows = numpy.round((90 - cls.latitudes()) / GRID_STEP).astype(int)
        columns = numpy.round((cls.longitudes() % 360) / GRID_STEP).astype(int)
        return world.reshape(WORLD_ROWS, WORLD_COLUMNS)[numpy.ix_(rows, columns)]

    @staticmethod
    def positions(latitudes: numpy.ndarray, longitudes: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]:
        """The row and column of each point, with the fraction left to the next ones."""
        return (NORTH_LATITUDE - latitudes) / GRID_STEP, (longitudes - WEST_LONGITUDE) / GRID_STEP
