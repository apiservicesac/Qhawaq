from __future__ import annotations

from datetime import datetime

from dooservice_kernel.http import Response

from qhawaq.modules.sources.schemas import CitationResponse

from .forecast_field import ForecastField


class ForecastFieldResponse(Response):
    """A grid over Peru for each time. The rows go south from `north` and the columns east from
    `west`, and every list runs row by row. The temperature is the one at `altitudes_meters`,
    the model's own terrain, and cools 6.5 degrees every kilometer up."""

    field: ForecastField
    source: CitationResponse
    issued_at: datetime
    north: float
    west: float
    step_degrees: float
    rows: int
    columns: int
    altitudes_meters: list[int]
    times: list[datetime]
    values: dict[str, list[list[float]]]
