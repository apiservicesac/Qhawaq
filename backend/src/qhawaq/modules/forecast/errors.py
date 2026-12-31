from __future__ import annotations

from dooservice_kernel.errors import NotFoundError


class NoForecastError(NotFoundError):
    code = "no_forecast"
