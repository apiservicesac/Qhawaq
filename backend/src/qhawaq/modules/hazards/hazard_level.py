from __future__ import annotations

from .constants import WILDFIRE_INTENSITIES


class HazardLevel:
    """The agency's own level as a number that can be compared. A level written in a way not
    seen before has no number, and its zone keeps the agency's words."""

    @staticmethod
    def number_of(label: str) -> int | None:
        normalized = " ".join(label.upper().split())
        number = normalized.removeprefix("NIVEL").strip()
        if number.isdecimal():
            return int(number)
        return WILDFIRE_INTENSITIES.get(normalized)
