from __future__ import annotations

from collections.abc import Mapping, Sequence

from .models import PlaceModel
from .place import Place


class PlaceRepository:
    ROWS_PER_INSERT = 200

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
            batch_size=self.ROWS_PER_INSERT,
            on_conflict=("code",),
            update_fields=("level", "name", "area", "center", "cell", "altitude_meters"),
        )
