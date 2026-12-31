from __future__ import annotations

from dooservice_kernel.errors import BadRequestError


class InvalidPeriodError(BadRequestError):
    code = "invalid_period"
    title = "Invalid Period"
