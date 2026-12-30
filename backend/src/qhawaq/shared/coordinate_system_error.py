from __future__ import annotations

from dooservice_kernel.errors import BadRequestError


class CoordinateSystemError(BadRequestError):
    code = "unsupported_coordinate_system"
    title = "Unsupported Coordinate System"
