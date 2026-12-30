from __future__ import annotations

from typing import ClassVar

import msgspec


class IgpAttributes(msgspec.Struct, frozen=True):
    """Our names for the columns of the IGP, whose own spelling is only here."""

    EVENT_DATE_COLUMN: ClassVar[str] = "fechaevento"

    code: str
    occurred_milliseconds: int = msgspec.field(name=EVENT_DATE_COLUMN)
    latitude: float = msgspec.field(name="lat")
    longitude: float = msgspec.field(name="lon")
    depth: float | None = msgspec.field(name="prof")
    magnitude: float | None = msgspec.field(name="magnitud")
    reference: str | None = msgspec.field(name="ref")
    intensity: str | None = msgspec.field(name="int_")

    @classmethod
    def columns(cls) -> list[str]:
        return [field.encode_name for field in msgspec.structs.fields(cls)]


class IgpFeature(msgspec.Struct, frozen=True):
    attributes: IgpAttributes


class IgpAnswer(msgspec.Struct, frozen=True):
    """An error arrives with status 200 and without `features`, so it does not decode."""

    features: list[IgpFeature]
