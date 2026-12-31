from __future__ import annotations

from datetime import datetime

from dooservice_kernel.http import Response


class NaturalEventResponse(Response):
    """The categories are NASA's own: floods, wildfires, volcanoes, landslides and others."""

    code: str
    title: str
    category: str
    url: str
    started_at: datetime
    closed_at: datetime | None
    latitude: float
    longitude: float
