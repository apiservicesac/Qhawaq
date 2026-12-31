from __future__ import annotations

from enum import StrEnum


class SourceState(StrEnum):
    WAITING = "waiting"
    CURRENT = "current"
    LATE = "late"
    FAILING = "failing"
