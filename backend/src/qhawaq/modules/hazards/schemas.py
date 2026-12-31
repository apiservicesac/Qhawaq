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


class LevelShareResponse(Response):
    level: int | None
    percent: float


class PlaceHazardResponse(Response):
    """`shares` tells how much of the place each level covers."""

    code: str
    name: str
    inside: str
    highest_level: int | None
    shares: list[LevelShareResponse]


class PlaceHazardsResponse(Response):
    """Without a bulletin in force, an empty list says nothing about the hazard."""

    kind: HazardKind
    valid_on: date
    in_force: bool
    places: list[PlaceHazardResponse]
