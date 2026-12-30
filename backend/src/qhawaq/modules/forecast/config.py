from __future__ import annotations

from typing import ClassVar

import msgspec


class ForecastConfig(msgspec.Struct, forbid_unknown_fields=True):
    section: ClassVar[str] = "forecast"

    directory: str = "data/forecasts"
