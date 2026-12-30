from __future__ import annotations

import numpy


class ForecastGrid:
    """The 0.25 degree cells of the GFS that cover Peru, inside its world grid."""

    STEP = 0.25
    NORTH = 1.0
    SOUTH = -19.5
    WEST = -82.5
    EAST = -67.5
    WORLD_ROWS = 721
    WORLD_COLUMNS = 1440

    @classmethod
    def latitudes(cls) -> numpy.ndarray:
        return numpy.arange(cls.NORTH, cls.SOUTH - cls.STEP / 2, -cls.STEP)

    @classmethod
    def longitudes(cls) -> numpy.ndarray:
        return numpy.arange(cls.WEST, cls.EAST + cls.STEP / 2, cls.STEP)

    @classmethod
    def crop(cls, world: numpy.ndarray) -> numpy.ndarray:
        """The world grid runs from the north pole south and from Greenwich east."""
        rows = numpy.round((90 - cls.latitudes()) / cls.STEP).astype(int)
        columns = numpy.round((cls.longitudes() % 360) / cls.STEP).astype(int)
        return world.reshape(cls.WORLD_ROWS, cls.WORLD_COLUMNS)[numpy.ix_(rows, columns)]
