from __future__ import annotations

from datetime import datetime
from typing import Any

import msgspec


class EonetCategory(msgspec.Struct, frozen=True):
    category: str = msgspec.field(name="id")


class EonetReport(msgspec.Struct, frozen=True):
    url: str


class EonetGeometry(msgspec.Struct, frozen=True):
    date: datetime
    type: str
    coordinates: list[Any]


class EonetEvent(msgspec.Struct, frozen=True):
    title: str
    link: str
    closed: datetime | None
    categories: list[EonetCategory]
    sources: list[EonetReport]
    geometry: list[EonetGeometry]
    code: str = msgspec.field(name="id")


class EonetAnswer(msgspec.Struct, frozen=True):
    events: list[EonetEvent]
