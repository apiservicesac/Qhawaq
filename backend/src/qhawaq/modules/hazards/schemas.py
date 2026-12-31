from __future__ import annotations

from datetime import date, datetime

from dooservice_kernel.http import Response

from .hazard_kind import HazardKind


class BulletinResponse(Response):
    kind: HazardKind
    valid_on: date
    forecast_day: int
    collected_at: datetime
    levels: list[int]
