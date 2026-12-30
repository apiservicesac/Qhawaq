from __future__ import annotations

from enum import StrEnum


class ForecastVariable(StrEnum):
    """What is read of each forecast, with its name in the index of a GFS file."""

    TEMPERATURE = "TMP:2 m above ground"
    WIND_EAST = "UGRD:10 m above ground"
    WIND_NORTH = "VGRD:10 m above ground"
    PRECIPITATION = "APCP:surface"
    ALTITUDE = "HGT:surface"
