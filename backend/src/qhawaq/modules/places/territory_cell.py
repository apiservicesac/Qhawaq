from __future__ import annotations

import msgspec


class TerritoryCell(msgspec.Struct, frozen=True):
    """An H3 cell with land of Peru, and the mean altitude of that land."""

    cell: str
    altitude_meters: float
