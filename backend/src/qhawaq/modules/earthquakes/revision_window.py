from __future__ import annotations

from datetime import UTC, datetime, timedelta

from .repository import EarthquakeRepository
from .seismic_agency import SeismicAgency


class RevisionWindow:
    """From when earthquakes are asked for: the start of the year the first time, and later a
    week before the last one stored, because agencies revise recent figures."""

    REVISED_FOR = timedelta(days=7)

    def __init__(self, earthquakes: EarthquakeRepository) -> None:
        self.earthquakes = earthquakes

    async def start(self, agency: SeismicAgency) -> datetime:
        latest = await self.earthquakes.latest_moment(agency)
        if latest is None:
            return datetime(datetime.now(UTC).year, 1, 1, tzinfo=UTC)
        return latest - self.REVISED_FOR
