from __future__ import annotations

import eccodes
import numpy

from qhawaq.modules.sources.errors import SourceDataError

from .constants import ABSENT_VALUE, WORLD_COLUMNS, WORLD_ROWS
from .forecast_grid import ForecastGrid


class GribReader:
    """Decodes one GRIB2 message and keeps the part over Peru."""

    @staticmethod
    def read(message: bytes) -> numpy.ndarray:
        try:
            handle = eccodes.codes_new_from_message(message)
        except eccodes.CodesInternalError as error:
            raise SourceDataError(f"Not a GRIB2 message: {error}") from error
        try:
            eccodes.codes_set(handle, "missingValue", ABSENT_VALUE)
            world = eccodes.codes_get_values(handle)
        except eccodes.CodesInternalError as error:
            raise SourceDataError(f"A damaged GRIB2 message: {error}") from error
        finally:
            eccodes.codes_release(handle)
        if world.size != WORLD_ROWS * WORLD_COLUMNS:
            raise SourceDataError(f"A grid of {world.size} points, not the one of 0.25 degrees")
        peru = ForecastGrid.crop(world)
        if (peru == ABSENT_VALUE).any():
            raise SourceDataError("The forecast has cells without a value over Peru")
        return peru.astype(numpy.float32)
