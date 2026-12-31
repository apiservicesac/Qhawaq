from __future__ import annotations

from collections.abc import Mapping, Sequence

from .models import PlaceModel
from .place import Place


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
