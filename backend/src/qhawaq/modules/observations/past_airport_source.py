from __future__ import annotations

from collections.abc import Mapping
import csv
from datetime import UTC, datetime
import io

from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.past_source import PastSource
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .constants import PAST_AIRPORT_ADDRESS, PAST_AIRPORT_COLUMNS, PAST_AIRPORT_DAYS
from .models import AirportObservationModel
from .repository import ObservationRepository


class PastAirportSource(PastSource):
    """METAR reports kept by the Iowa Environmental Mesonet: NOAA only gives those of the last days."""

    name = "past airport measurements"

    def __init__(self, downloader: Downloader, observations: ObservationRepository) -> None:
        self.downloader = downloader
        self.observations = observations

    async def collect(self, period: Period) -> int:
        airports = await self.observations.airports()
        records = 0
        for part in period.parts(PAST_AIRPORT_DAYS):
            content = await self.downloader.read(PAST_AIRPORT_ADDRESS, self.question(part))
            found = [
                self.observation(row, airports[row["station"]])
                for row in csv.DictReader(io.StringIO(content.decode()))
                if row["station"] in airports
            ]
            await self.observations.add_airports(found)
            records += len(found)
        return records

    def question(self, period: Period) -> dict[str, str | list[str]]:
        start, end = PeruTime.start_of(period.start), PeruTime.range_of(period.end)[1]
        return {
            "network": "PE__ASOS",
            "data": PAST_AIRPORT_COLUMNS,
            "sts": f"{start.astimezone(UTC):%Y-%m-%dT%H:%MZ}",
            "ets": f"{end.astimezone(UTC):%Y-%m-%dT%H:%MZ}",
            "tz": "Etc/UTC",
            "format": "onlycomma",
            "missing": "empty",
            "report_type": ["3", "4"],
        }

    def observation(self, row: Mapping[str, str], airport: AirportObservationModel) -> AirportObservationModel:
        temperature, wind, direction = (self.number(row[column]) for column in ("tmpc", "sknt", "drct"))
        return AirportObservationModel(
            airport=airport.airport,
            airport_name=airport.airport_name,
            observed_at=datetime.fromisoformat(row["valid"]).replace(tzinfo=UTC),
            location=airport.location,
            altitude_meters=airport.altitude_meters,
            temperature_celsius=temperature,
            wind_knots=wind,
            wind_direction_degrees=None if direction is None else round(direction),
            report=row["metar"],
        )

    @staticmethod
    def number(text: str) -> float | None:
        return float(text) if text else None
