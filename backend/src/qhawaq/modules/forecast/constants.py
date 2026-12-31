from __future__ import annotations

from .forecast_variable import ForecastVariable

GFS_ADDRESS = "https://noaa-gfs-bdp-pds.s3.amazonaws.com"
HOURS_BETWEEN_CYCLES = 6
CYCLES_SEARCHED = 4
FORECAST_HOURS = tuple(range(3, 169, 3))
SIMULTANEOUS_HOURS = 6
HOURLY_VARIABLES = (
    ForecastVariable.TEMPERATURE,
    ForecastVariable.WIND_EAST,
    ForecastVariable.WIND_NORTH,
    ForecastVariable.PRECIPITATION,
)
ZERO_CELSIUS_IN_KELVIN = 273.15
ABSENT_VALUE = 1e20

# The world grid of the GFS and the part of it that covers Peru, in degrees.
GRID_STEP = 0.25
WORLD_ROWS = 721
WORLD_COLUMNS = 1440
NORTH_LATITUDE = 1.0
SOUTH_LATITUDE = -19.5
WEST_LONGITUDE = -82.5
EAST_LONGITUDE = -67.5

CELLS_PER_CHUNK = 16
