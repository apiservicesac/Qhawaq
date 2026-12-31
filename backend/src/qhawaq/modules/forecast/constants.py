from __future__ import annotations

from .forecast_variable import ForecastVariable

GFS_ADDRESS = "https://noaa-gfs-bdp-pds.s3.amazonaws.com"
HOURS_BETWEEN_CYCLES = 6
CYCLES_SEARCHED = 4
DAYS_COVERED = 7
HOURS_PER_STEP = 3
FORECAST_HOURS = tuple(range(HOURS_PER_STEP, DAYS_COVERED * 24 + 1, HOURS_PER_STEP))
# Of a past day, only the hours of the run of midnight that cover it whole in Peru.
PAST_DAY_HOURS = tuple(range(HOURS_PER_STEP, 28, HOURS_PER_STEP))
SIMULTANEOUS_HOURS = 6
HOURLY_VARIABLES = (
    ForecastVariable.TEMPERATURE,
    ForecastVariable.WIND_EAST,
    ForecastVariable.WIND_NORTH,
    ForecastVariable.PRECIPITATION,
)
# The standard atmosphere cools 6.5 degrees every kilometer up.
CELSIUS_LOST_PER_METER = 0.0065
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
FIELD_CACHE_SECONDS = 600
