from __future__ import annotations

from .hazard_kind import HazardKind
from .hazard_layer import HazardLayer


class HazardLayers:
    RIVER_FLOOD_DAYS = 7

    RIVER_FLOODS = tuple(
        HazardLayer(
            kind=HazardKind.RIVER_FLOOD,
            layer=f"dhi-seh-sonics:SONICS-PRONOSTICO-{day:02d}",
            level="nivel",
            published="fecha",
            forecast_day=day,
        )
        for day in range(1, RIVER_FLOOD_DAYS + 1)
    )
    GULLIES = HazardLayer(
        kind=HazardKind.GULLY,
        layer="g_prono_pp_24h:view_aviso24h",
        level="nivel",
        published="fecha",
        description="descripcio",
        advice="recomendac",
    )
    WILDFIRES = HazardLayer(
        kind=HazardKind.WILDFIRE,
        layer="g_09_03:09_03_999_03_001_513_0000_00_00",
        level="intensidad",
        published="fecha",
        description="rango",
    )
    WEATHER = HazardLayer(
        kind=HazardKind.WEATHER,
        layer="g_aviso:view_aviso",
        level="nivel",
        published="fecha_emi",
        description="cod_fen",
        starts="fech_ini",
        ends="fech_fin",
    )
