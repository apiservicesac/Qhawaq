from __future__ import annotations

import msgspec


class LevelShare(msgspec.Struct, frozen=True):
    level: int | None
    percent: float
