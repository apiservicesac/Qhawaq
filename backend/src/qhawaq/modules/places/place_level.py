from __future__ import annotations

from enum import StrEnum


class PlaceLevel(StrEnum):
    DEPARTMENT = "department"
    PROVINCE = "province"
    DISTRICT = "district"

    @property
    def code_length(self) -> int:
        """The digits of its ubigeo: each level adds two to the one that contains it."""
        return 2 * (list(PlaceLevel).index(self) + 1)
