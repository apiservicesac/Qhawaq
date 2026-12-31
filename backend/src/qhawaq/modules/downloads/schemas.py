from __future__ import annotations

from dooservice_kernel.http import Response


class DatasetResponse(Response):
    name: str
    title: str
    source: str
    longest_days: int
