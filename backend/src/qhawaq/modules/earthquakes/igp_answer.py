from __future__ import annotations

import msgspec

from .constants import IGP_COLUMNS


class IgpAttributes(msgspec.Struct, frozen=True, rename=IGP_COLUMNS):
    code: str
    occurred_milliseconds: int
    latitude: float
    longitude: float
    depth: float | None
    magnitude: float | None
    reference: str | None
    intensity: str | None


class IgpFeature(msgspec.Struct, frozen=True):
    attributes: IgpAttributes


class IgpAnswer(msgspec.Struct, frozen=True):
    """An error arrives with status 200 and without `features`, so it does not decode."""

    features: list[IgpFeature]
