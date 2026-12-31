from __future__ import annotations

from dooservice_kernel.errors import BadRequestError, NotFoundError


class PlaceNotFoundError(NotFoundError):
    code = "place_not_found"
    title = "Place Not Found"


class OutsidePeruError(NotFoundError):
    code = "outside_peru"
    title = "Outside Peru"


class InvalidZoneError(BadRequestError):
    code = "invalid_zone"
    title = "Invalid Zone"
