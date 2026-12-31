from __future__ import annotations

import msgspec


class LegendClass(msgspec.Struct, frozen=True):
    """A color and what it stands for: the values of the layer's column from `minimum` up to
    `below`, without reaching it. Without them, everything."""

    label: str
    color: str
    opacity: float = 1
    minimum: float | None = None
    below: float | None = None

    @classmethod
    def of_level(cls, level: int, label: str, color: str, opacity: float) -> LegendClass:
        return cls(label, color, opacity, level, level + 1)
