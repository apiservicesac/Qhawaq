from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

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
