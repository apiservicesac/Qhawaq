from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from dooservice_kernel.uow import UnitOfWork

from .hazard_bulletin import HazardBulletin
from .hazard_layer import HazardLayer
from .models import HazardAreaModel, HazardBulletinModel, HazardZoneModel


class HazardRepository:
    AREAS_PER_INSERT = 500

    async def latest(self, layer: HazardLayer) -> HazardBulletinModel | None:
        return (
            await HazardBulletinModel.filter(kind=layer.kind, forecast_day=layer.forecast_day)
            .order_by("-collected_at")
            .first()
        )

    async def count_zones(self, bulletin: HazardBulletinModel) -> int:
        return await HazardZoneModel.filter(bulletin_id=bulletin.id).count()

    async def save(self, bulletin: HazardBulletin) -> None:
        """The bulletin takes the place of an earlier one for the same day."""
        async with UnitOfWork.atomic():
            await HazardBulletinModel.filter(
                kind=bulletin.kind, forecast_day=bulletin.forecast_day, valid_on=bulletin.valid_on
            ).delete()
            stored = await HazardBulletinModel.create(
                id=uuid4(),
                kind=bulletin.kind,
                forecast_day=bulletin.forecast_day,
                valid_on=bulletin.valid_on,
                signature=bulletin.signature,
                collected_at=datetime.now(UTC),
            )
            for zone in bulletin.zones:
                stored_zone = await HazardZoneModel.create(
                    id=uuid4(),
                    bulletin=stored,
                    label=zone.label,
                    level=zone.level,
                    description=zone.description,
                    advice=zone.advice,
                    starts_at=zone.starts_at,
                    ends_at=zone.ends_at,
                )
                await HazardAreaModel.bulk_create(
                    [HazardAreaModel(zone=stored_zone, area=area) for area in zone.areas],
                    batch_size=self.AREAS_PER_INSERT,
                )
