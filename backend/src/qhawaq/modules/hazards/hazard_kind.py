from __future__ import annotations

from enum import StrEnum


class HazardKind(StrEnum):
    RIVER_FLOOD = "river_flood"
    GULLY = "gully"
    WILDFIRE = "wildfire"
    WEATHER = "weather"
