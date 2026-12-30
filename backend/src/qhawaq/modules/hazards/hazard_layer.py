from __future__ import annotations

import msgspec

from .hazard_kind import HazardKind


class HazardLayer(msgspec.Struct, frozen=True):
    """A SENAMHI layer and the names it gives to its columns."""

    kind: HazardKind
    layer: str
    level: str
    published: str
    forecast_day: int = 1
    description: str = ""
    advice: str = ""
    starts: str = ""
    ends: str = ""

    def signature_columns(self) -> list[str]:
        return [column for column in (self.level, self.published, self.starts, self.ends) if column]
