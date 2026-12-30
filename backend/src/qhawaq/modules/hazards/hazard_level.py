from __future__ import annotations

from typing import ClassVar


class HazardLevel:
    """The agency's own level as a number that can be compared. A level written in a way not
    seen before has no number, and its zone keeps the agency's words."""

    WILDFIRE_INTENSITIES: ClassVar[dict[str, int]] = {
        "BAJO": 1,
        "MODERADO": 2,
        "ALTO": 3,
        "MUY ALTO": 4,
        "EXTREMO": 5,
    }

    @classmethod
    def number_of(cls, label: str) -> int | None:
        normalized = " ".join(label.upper().split())
        number = normalized.removeprefix("NIVEL").strip()
        if number.isdecimal():
            return int(number)
        return cls.WILDFIRE_INTENSITIES.get(normalized)
