from __future__ import annotations

import msgspec


class UsgsProperties(msgspec.Struct, frozen=True):
    occurred_milliseconds: int = msgspec.field(name="time")
    magnitude: float | None = msgspec.field(name="mag")
    place: str | None = None


class UsgsGeometry(msgspec.Struct, frozen=True):
    coordinates: tuple[float, float, float | None]


class UsgsFeature(msgspec.Struct, frozen=True):
    code: str = msgspec.field(name="id")
    properties: UsgsProperties
    geometry: UsgsGeometry


class UsgsAnswer(msgspec.Struct, frozen=True):
    features: list[UsgsFeature]
