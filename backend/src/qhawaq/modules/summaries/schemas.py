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


class CountryDayResponse(Response):
    """A day of the whole country, one column for each value, in the order of `cells`. An empty
    value means there is no data."""

    day: date
    cells: list[str]
    minimum_temperature_celsius: list[float | None]
    maximum_temperature_celsius: list[float | None]
    precipitation_millimeters: list[float | None]
    maximum_wind_meters_per_second: list[float | None]


class CountryWeekResponse(Response):
    """The rain of the days from `start` that there is data of, up to seven, added up in every
    cell. `days` tells how many they are."""

    start: date
    days: int
    cells: list[str]
    precipitation_millimeters: list[float | None]


class LayerDaysResponse(Response):
    """The days there is something to show of a layer."""

    layer: str
    days: list[date]


class HistoryResponse(Response):
    cell: str
    days: list[CellDayResponse]
