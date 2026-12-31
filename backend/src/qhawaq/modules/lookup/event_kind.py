from __future__ import annotations

from enum import StrEnum


class EventKind(StrEnum):
    RIVER_FLOOD = "river_flood"
    GULLY = "gully"
    WILDFIRE = "wildfire"
    WEATHER = "weather"
    EARTHQUAKE = "earthquake"
    HEAVY_RAIN = "heavy_rain"
    NATURAL_EVENT = "natural_event"
