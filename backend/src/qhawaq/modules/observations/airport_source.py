from __future__ import annotations

from datetime import UTC, datetime, timedelta

from shapely import Point

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.source import Source

from .airport_report import AirportReport
from .models import AirportObservationModel
from .repository import ObservationRepository


class AirportSource(Source):
    name = "noaa_metar"
    title = "Mediciones de aeropuertos, METAR"
    agency = "NOAA"
    server = "aviation_weather"
    interval = timedelta(hours=1)

    ADDRESS = "https://aviationweather.gov/api/data/metar"
    EXTENT = "-18.5,-81.5,0,-68.5"
    HOURS_ASKED = "24"

    def __init__(self, downloader: Downloader, observations: ObservationRepository) -> None:
        self.downloader = downloader
        self.observations = observations

    async def collect(self) -> Collection:
        reports = await self.downloader.read_json(
            self.ADDRESS, list[AirportReport], {"bbox": self.EXTENT, "format": "json", "hours": self.HOURS_ASKED}
        )
        latest_versions = {(report.airport, report.observed_seconds): report for report in reversed(reports)}
        await self.observations.save_airports([self.observation(report) for report in latest_versions.values()])
        return Collection(len(latest_versions), await self.observations.latest_airport_moment())

    def observation(self, report: AirportReport) -> AirportObservationModel:
        return AirportObservationModel(
            airport=report.airport,
            airport_name=report.airport_name,
            observed_at=datetime.fromtimestamp(report.observed_seconds, UTC),
            location=Point(report.longitude, report.latitude),
            altitude_meters=report.altitude,
            temperature_celsius=report.temperature,
            wind_knots=report.wind_speed,
            wind_direction_degrees=report.wind_direction if isinstance(report.wind_direction, int) else None,
            report=report.report,
        )
