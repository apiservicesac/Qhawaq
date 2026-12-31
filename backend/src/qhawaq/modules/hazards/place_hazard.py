from __future__ import annotations

import msgspec

from .level_share import LevelShare


class PlaceHazard(msgspec.Struct, frozen=True):
    """`inside` names what contains the place, as in «Piura, Piura»."""

    code: str
    name: str
    inside: str
    shares: list[LevelShare]

    @property
    def highest_level(self) -> int | None:
        return max((share.level for share in self.shares if share.level is not None), default=None)
