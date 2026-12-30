from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from msgspec.structs import asdict

from .earthquake import Earthquake
from .models import EarthquakeModel
from .seismic_agency import SeismicAgency


class EarthquakeRepository:
    IDENTITY = ("agency", "code")
    REVISED = ("occurred_at", "location", "depth_kilometers", "magnitude", "reference", "intensity")
    ROWS_PER_INSERT = 500

    async def latest_moment(self, agency: SeismicAgency) -> datetime | None:
        latest = await EarthquakeModel.filter(agency=agency).order_by("-occurred_at").first()
        return latest.occurred_at if latest else None

    async def save(self, earthquakes: Sequence[Earthquake]) -> None:
        """An earthquake already stored takes the agency's revised figures."""
        await EarthquakeModel.bulk_create(
            [EarthquakeModel(**asdict(earthquake)) for earthquake in earthquakes],
            batch_size=self.ROWS_PER_INSERT,
            on_conflict=self.IDENTITY,
            update_fields=self.REVISED,
        )
