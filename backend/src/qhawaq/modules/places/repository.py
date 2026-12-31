from __future__ import annotations

from collections.abc import Mapping, Sequence

from shapely.geometry.base import BaseGeometry

from qhawaq.shared.spatial_query import SpatialQuery

from .errors import PlaceNotFoundError
from .models import PlaceModel
from .place import Place
from .place_level import PlaceLevel


class PlaceRepository:
    async def save(self, places: Sequence[Place], altitudes: Mapping[str, float]) -> None:
        await PlaceModel.bulk_create(
            [
                PlaceModel(
                    code=place.code,
                    level=place.level,
                    name=place.name,
                    area=place.area,
                    center=place.center,
                    cell=place.cell,
                    altitude_meters=altitudes[place.code],
                )
                for place in places
            ],
            on_conflict=("code",),
            update_fields=("level", "name", "area", "center", "cell", "altitude_meters"),
        )
        await SpatialQuery.rows("UPDATE places SET square_kilometers = ST_Area(area::geography) / 1000000")

    async def department_areas(self) -> list[BaseGeometry]:
        departments = await PlaceModel.filter(level=PlaceLevel.DEPARTMENT).order_by("code")
        return [department.area for department in departments]

    async def get(self, code: str) -> PlaceModel:
        place = await PlaceModel.get_or_none(code=code)
        if place is None:
            raise PlaceNotFoundError(f"No place has the code {code}")
        return place
