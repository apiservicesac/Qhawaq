from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.uow import UnitOfWork

from .models import TerritoryCellModel
from .territory_cell import TerritoryCell


class CellRepository:
    async def all(self) -> list[TerritoryCell]:
        stored = await TerritoryCellModel.all().order_by("cell")
        return [TerritoryCell(row.cell, row.altitude_meters) for row in stored]

    async def replace(self, cells: Sequence[TerritoryCell]) -> None:
        async with UnitOfWork.atomic():
            await TerritoryCellModel.all().delete()
            await TerritoryCellModel.bulk_create(
                [TerritoryCellModel(cell=cell.cell, altitude_meters=cell.altitude_meters) for cell in cells]
            )
