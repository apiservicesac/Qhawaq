from __future__ import annotations

from shapely import Polygon, box
from shapely.geometry.base import BaseGeometry

from .errors import InvalidZoneError
from .repository import PlaceRepository


class ZoneReader:
    """Turns what a request says of its zone, the code of a place, a box or a polygon, into its shape."""

    def __init__(self, places: PlaceRepository) -> None:
        self.places = places

    async def required(self, place: str | None, bounds: str | None) -> BaseGeometry:
        zone = await self.optional(place, bounds)
        if zone is None:
            raise InvalidZoneError("Give a zone, as place=0801 or as box=-72.5,-14,-71.5,-13")
        return zone

    async def optional(self, place: str | None, bounds: str | None, corners: str | None = None) -> BaseGeometry | None:
        if sum(1 for zone in (place, bounds, corners) if zone) > 1:
            raise InvalidZoneError("Give a place, a box or a polygon, only one of them")
        if place:
            return (await self.places.get(place)).area
        if corners:
            return self.polygon_of(corners)
        return self.box_of(bounds) if bounds else None

    def polygon_of(self, corners: str) -> BaseGeometry:
        try:
            points = [(float(longitude), float(latitude)) for longitude, latitude in map(self.pair, corners.split(";"))]
        except ValueError as error:
            raise InvalidZoneError("A polygon is longitude,latitude;longitude,latitude;…") from error
        if len(points) < 3 or not all(-180 <= east <= 180 and -90 <= north <= 90 for east, north in points):
            raise InvalidZoneError("A polygon has three corners or more, all of them on Earth")
        polygon = Polygon(points)
        if not polygon.is_valid or not polygon.area:
            raise InvalidZoneError("The sides of a polygon do not cross")
        return polygon

    @staticmethod
    def pair(corner: str) -> tuple[str, str]:
        longitude, latitude = corner.split(",")
        return longitude, latitude

    def box_of(self, bounds: str) -> BaseGeometry:
        try:
            west, south, east, north = (float(side) for side in bounds.split(","))
        except ValueError as error:
            raise InvalidZoneError("A box is west,south,east,north in degrees") from error
        if not (-180 <= west < east <= 180 and -90 <= south < north <= 90):
            raise InvalidZoneError("A box goes from its west to its east and from its south to its north")
        return box(west, south, east, north)
