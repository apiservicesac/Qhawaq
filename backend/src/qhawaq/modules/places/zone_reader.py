from __future__ import annotations

from shapely import box
from shapely.geometry.base import BaseGeometry

from .errors import InvalidZoneError
from .repository import PlaceRepository


class ZoneReader:
    """Turns what a request says of its zone, the code of a place or a box, into its shape."""

    def __init__(self, places: PlaceRepository) -> None:
        self.places = places

    async def required(self, place: str | None, bounds: str | None) -> BaseGeometry:
        zone = await self.optional(place, bounds)
        if zone is None:
            raise InvalidZoneError("Give a zone, as place=0801 or as box=-72.5,-14,-71.5,-13")
        return zone

    async def optional(self, place: str | None, bounds: str | None) -> BaseGeometry | None:
        if place and bounds:
            raise InvalidZoneError("Give a place or a box, not both")
        if place:
            return (await self.places.get(place)).area
        return self.box_of(bounds) if bounds else None

    def box_of(self, bounds: str) -> BaseGeometry:
        try:
            west, south, east, north = (float(side) for side in bounds.split(","))
        except ValueError as error:
            raise InvalidZoneError("A box is west,south,east,north in degrees") from error
        if not (-180 <= west < east <= 180 and -90 <= south < north <= 90):
            raise InvalidZoneError("A box goes from its west to its east and from its south to its north")
        return box(west, south, east, north)
