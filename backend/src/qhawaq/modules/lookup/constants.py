from __future__ import annotations

from qhawaq.modules.hazards.hazard_kind import HazardKind

EARTHQUAKE_KILOMETERS = 100
EARTHQUAKE_DAYS = 30

HAZARD_SOURCES = {
    HazardKind.WEATHER: "senamhi_weather_warnings",
    HazardKind.GULLY: "senamhi_gullies",
    HazardKind.RIVER_FLOOD: "senamhi_river_floods",
    HazardKind.WILDFIRE: "senamhi_wildfires",
}
EARTHQUAKE_SOURCES = {"IGP": "igp_earthquakes", "USGS": "usgs_earthquakes"}
FORECAST_SOURCE = "noaa_gfs"
