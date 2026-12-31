from __future__ import annotations

from datetime import date, timedelta
from uuid import UUID, uuid4

from dooservice_kernel.uow import UnitOfWork

from qhawaq.shared.peru_time import PeruTime

from .constants import KEPT_DAYS
from .hazard_bulletin import HazardBulletin
from .hazard_kind import HazardKind
from .hazard_layer import HazardLayer
from .hazard_zone import HazardZone
from .models import HazardAreaModel, HazardBulletinModel, HazardZoneModel


class HazardRepository:
    async def latest(self, layer: HazardLayer) -> HazardBulletinModel | None:
        return (
            await HazardBulletinModel.filter(kind=layer.kind, forecast_day=layer.forecast_day)
            .order_by("-collected_at")
            .first()
        )

    async def of_day(self, layer: HazardLayer, day: date) -> HazardBulletinModel | None:
        return await HazardBulletinModel.get_or_none(kind=layer.kind, forecast_day=layer.forecast_day, valid_on=day)

    async def days(self, kind: HazardKind) -> set[date]:
        return set(await HazardBulletinModel.filter(kind=kind).values_list("valid_on", flat=True))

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
                collected_at=bulletin.collected_at,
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
                )

    async def identifiers(self) -> list[UUID]:
        return await HazardBulletinModel.all().order_by("collected_at").values_list("id", flat=True)

    async def needed(self) -> set[UUID]:
        """The last bulletin collected of each hazard and forecast day, and for a year the one
        that holds for each day, so that the map can go back to it."""
        oldest = PeruTime.today() - timedelta(days=KEPT_DAYS)
        latest: dict[tuple[HazardKind, int], UUID] = {}
        holding: dict[tuple[HazardKind, date], UUID] = {}
        for bulletin in await HazardBulletinModel.all().order_by("-forecast_day", "collected_at"):
            latest[bulletin.kind, bulletin.forecast_day] = bulletin.id
            if bulletin.valid_on >= oldest:
                holding[bulletin.kind, bulletin.valid_on] = bulletin.id
        return {*latest.values(), *holding.values()}

    async def outline(self, identifier: UUID) -> HazardBulletin:
        """The bulletin without its zones."""
        return self.bulletin(await HazardBulletinModel.get(id=identifier), [])

    async def count_areas(self, identifier: UUID) -> int:
        return await HazardAreaModel.filter(zone__bulletin_id=identifier).count()

    async def read(self, identifier: UUID) -> HazardBulletin:
        stored = await HazardBulletinModel.get(id=identifier).prefetch_related("zones__areas")
        zones = [
            HazardZone(
                label=zone.label,
                level=zone.level,
                description=zone.description,
                advice=zone.advice,
                starts_at=zone.starts_at,
                ends_at=zone.ends_at,
                areas=[area.area for area in zone.areas],
            )
            for zone in stored.zones
        ]
        return self.bulletin(stored, zones)

    def bulletin(self, stored: HazardBulletinModel, zones: list[HazardZone]) -> HazardBulletin:
        return HazardBulletin(
            kind=stored.kind,
            forecast_day=stored.forecast_day,
            valid_on=stored.valid_on,
            signature=stored.signature,
            collected_at=stored.collected_at,
            zones=zones,
        )

    async def delete(self, identifier: UUID) -> None:
        await HazardBulletinModel.filter(id=identifier).delete()
