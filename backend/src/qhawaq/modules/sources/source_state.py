from __future__ import annotations

from enum import StrEnum


class SourceState(StrEnum):
    WAITING = "sin_datos"
    CURRENT = "al_dia"
    LATE = "atrasada"
    FAILING = "con_fallas"
