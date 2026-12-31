from __future__ import annotations

from enum import StrEnum


class BulletinStatus(StrEnum):
    IN_FORCE = "in_force"
    NO_BULLETIN = "no_bulletin"

    @classmethod
    def of(cls, in_force: bool) -> BulletinStatus:
        return cls.IN_FORCE if in_force else cls.NO_BULLETIN
