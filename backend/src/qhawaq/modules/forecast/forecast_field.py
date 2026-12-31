from __future__ import annotations

from enum import StrEnum


class ForecastField(StrEnum):
    """What the map paints over the whole country."""

    TEMPERATURE = "temperature"
    PRECIPITATION = "precipitation"
    WIND = "wind"
