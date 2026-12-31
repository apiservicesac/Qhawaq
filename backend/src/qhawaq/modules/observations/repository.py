from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime

from tortoise.queryset import QuerySet

from qhawaq.shared.peru_time import PeruTime

from .models import AirportObservationModel, WeatherStationModel


class ObservationRepository:
    async def save_airports(self, observations: Sequence[AirportObservationModel]) -> None:
        await AirportObservationModel.bulk_create(
            observations,
            on_conflict=("airport", "observed_at"),
            update_fields=("temperature_celsius", "wind_knots", "wind_direction_degrees", "report"),
        )

    async def latest_airport_moment(self) -> datetime | None:
        latest = await AirportObservationModel.all().order_by("-observed_at").first()
        return latest.observed_at if latest else None

    async def save_stations(self, stations: Sequence[WeatherStationModel]) -> None:
        await WeatherStationModel.bulk_create(
            stations,
            on_conflict=("code",),
            update_fields=(
                "name",
                "category",
                "location",
                "altitude_meters",
                "department",
                "province",
                "district",
            ),
        )

    async def airport_days(self) -> list[date]:
        return PeruTime.days_of(await AirportObservationModel.all().values_list("observed_at", flat=True))

    async def airports_of_day(self, day: date) -> list[AirportObservationModel]:
        return await self.airports_on(day).order_by("observed_at", "airport")

    async def delete_airport_day(self, day: date) -> None:
        await self.airports_on(day).delete()

    def airports_on(self, day: date) -> QuerySet[AirportObservationModel]:
        start, end = PeruTime.range_of(day)
        return AirportObservationModel.filter(observed_at__gte=start, observed_at__lt=end)
