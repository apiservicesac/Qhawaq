from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime

from msgspec.structs import asdict
from tortoise.queryset import QuerySet

from qhawaq.shared.peru_time import PeruTime

from .earthquake import Earthquake
from .models import EarthquakeModel
from .seismic_agency import SeismicAgency


class EarthquakeRepository:
    async def latest_moment(self, agency: SeismicAgency) -> datetime | None:
        latest = await EarthquakeModel.filter(agency=agency).order_by("-occurred_at").first()
        return latest.occurred_at if latest else None

    async def save(self, earthquakes: Sequence[Earthquake]) -> None:
        """An earthquake already stored takes the agency's revised figures."""
        await EarthquakeModel.bulk_create(
            [EarthquakeModel(**asdict(earthquake)) for earthquake in earthquakes],
            on_conflict=("agency", "code"),
            update_fields=("occurred_at", "location", "depth_kilometers", "magnitude", "reference", "intensity"),
        )

    async def days(self) -> list[date]:
        return PeruTime.days_of(await EarthquakeModel.all().values_list("occurred_at", flat=True))

    async def of_day(self, day: date) -> list[EarthquakeModel]:
        return await self.on(day).order_by("occurred_at", "id")

    async def delete_day(self, day: date) -> None:
        await self.on(day).delete()

    def on(self, day: date) -> QuerySet[EarthquakeModel]:
        start, end = PeruTime.range_of(day)
        return EarthquakeModel.filter(occurred_at__gte=start, occurred_at__lt=end)
