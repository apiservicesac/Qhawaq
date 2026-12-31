from __future__ import annotations

from datetime import date

from dooservice_kernel.http import Response


class CellDayResponse(Response):
    """An empty value means there is no data; a level of 0, that the agency gives none there.
    Days archived before a column existed do not have it."""

    day: date
    minimum_temperature_celsius: float | None = None
    maximum_temperature_celsius: float | None = None
    precipitation_millimeters: float | None = None
    maximum_wind_meters_per_second: float | None = None
    river_flood_level: int | None = None
    gully_level: int | None = None
    wildfire_level: int | None = None
    earthquakes: int | None = None
    earthquakes_within_100_kilometers: int | None = None
    strongest_earthquake_magnitude: float | None = None
    strongest_earthquake_kilometers: float | None = None


class HistoryResponse(Response):
    cell: str
    days: list[CellDayResponse]
