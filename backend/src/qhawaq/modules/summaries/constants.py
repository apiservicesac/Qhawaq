from __future__ import annotations

SECONDS_BETWEEN_SUMMARIES = 3600
DAYS_BEFORE = 1
DAYS_AHEAD = 6
LONGEST_HISTORY_DAYS = 366
WEEK_DAYS = 7
CACHE_SECONDS = 300

WEATHER_LAYER = "weather_summary"
WEATHER_COLUMNS = (
    "minimum_temperature_celsius",
    "maximum_temperature_celsius",
    "precipitation_millimeters",
    "maximum_wind_meters_per_second",
)

EARTH_RADIUS_KILOMETERS = 6371
NEARBY_KILOMETERS = 100
# How far the strongest earthquake of the day is looked for.
FELT_KILOMETERS = 300
