from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from msgspec.structs import asdict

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
