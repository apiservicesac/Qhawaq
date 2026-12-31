from __future__ import annotations

from datetime import timedelta

from shapely import box

from .hazard_kind import HazardKind
from .hazard_layer import HazardLayer

SECONDS_BETWEEN_UPKEEPS = 600
SECONDS_BETWEEN_MEASURINGS = 60
KEPT_DAYS = 366
FULL_DOWNLOAD_EVERY = timedelta(days=1)
ALLOWED_EXTENT = box(-86, -22, -64, 4)
WILDFIRE_INTENSITIES = {"BAJO": 1, "MODERADO": 2, "ALTO": 3, "MUY ALTO": 4, "EXTREMO": 5}

# SENAMHI's layers, with the names it gives to its columns.
RIVER_FLOOD_LAYERS = tuple(
    HazardLayer(
        kind=HazardKind.RIVER_FLOOD,
        layer=f"dhi-seh-sonics:SONICS-PRONOSTICO-{day:02d}",
        level="nivel",
        published="fecha",
        forecast_day=day,
    )
    for day in range(1, 8)
)
GULLY_LAYER = HazardLayer(
    kind=HazardKind.GULLY,
    layer="g_prono_pp_24h:view_aviso24h",
    level="nivel",
    published="fecha",
    description="descripcio",
    advice="recomendac",
)
WILDFIRE_LAYER = HazardLayer(
    kind=HazardKind.WILDFIRE,
    layer="g_09_03:09_03_999_03_001_513_0000_00_00",
    level="intensidad",
    published="fecha",
    description="rango",
)
WEATHER_WARNING_LAYER = HazardLayer(
    kind=HazardKind.WEATHER,
    layer="g_aviso:view_aviso",
    level="nivel",
    published="fecha_emi",
    description="cod_fen",
    starts="fech_ini",
    ends="fech_fin",
)

# Some numbers of warnings are never used: the year ends after this many in a row.
UNUSED_NUMBERS_AT_THE_END = 15
HIGHEST_NUMBER = 1000
ENDED_WARNINGS_IN_A_ROW = 15
LONGEST_WARNING = timedelta(days=15)

WIDEST_ZONE_DEGREES = 10

# Less than this is the edge of a neighbor and not a hazard of the place.
SMALLEST_SHARE_PERCENT = 0.1
