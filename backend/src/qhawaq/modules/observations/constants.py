from __future__ import annotations

from datetime import timedelta

AIRPORT_ADDRESS = "https://aviationweather.gov/api/data/metar"
STATION_LAYER = "g_99_01:99_01_001_03_001_000_0000_00_00"

# Past reports, asked for in parts of these days.
PAST_AIRPORT_ADDRESS = "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py"
PAST_AIRPORT_COLUMNS = ["tmpc", "sknt", "drct", "metar"]
PAST_AIRPORT_DAYS = 31
DAYS_OF_KNOWN_AIRPORTS = timedelta(days=7)
ROWS_PER_INSERT = 1000

# Our names for each agency's columns.
AIRPORT_COLUMNS = {
    "airport": "icaoId",
    "airport_name": "name",
    "observed_seconds": "obsTime",
    "latitude": "lat",
    "longitude": "lon",
    "altitude": "elev",
    "temperature": "temp",
    "wind_speed": "wspd",
    "wind_direction": "wdir",
    "report": "rawOb",
}
STATION_COLUMNS = {
    "code": "codigo",
    "name": "estacion",
    "category": "categoria",
    "latitude": "latitud",
    "longitude": "longitud",
    "altitude": "altitud",
    "department": "departamento",
    "province": "provincia",
    "district": "distrito",
}
