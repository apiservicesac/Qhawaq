from __future__ import annotations

from dooservice_kernel.http import Response

from .place_level import PlaceLevel


class PlaceResponse(Response):
    """`code` is the official ubigeo."""

    code: str
    level: PlaceLevel
    name: str
    altitude_meters: float
    square_kilometers: float
    latitude: float
    longitude: float
    cell: str
