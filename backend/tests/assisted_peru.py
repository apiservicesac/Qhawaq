from __future__ import annotations

from collections.abc import AsyncGenerator, Mapping
from contextlib import asynccontextmanager
from datetime import UTC, date, datetime, time, timedelta
from typing import Any

import h3
import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
import numpy
import pyarrow
from shapely import MultiPolygon, Point, box
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.earthquakes.earthquake import Earthquake
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.earthquakes.seismic_agency import SeismicAgency
from qhawaq.modules.forecast.constants import FORECAST_HOURS
from qhawaq.modules.forecast.forecast_grid import ForecastGrid
from qhawaq.modules.forecast.forecast_run import ForecastRun
from qhawaq.modules.forecast.forecast_store import ForecastStore
from qhawaq.modules.hazards.hazard_bulletin import HazardBulletin
from qhawaq.modules.hazards.hazard_coverage import HazardCoverage
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.hazards.hazard_zone import HazardZone
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.places.constants import CELL_RESOLUTION
from qhawaq.modules.places.place import Place
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.sources.repository import CollectionRunRepository

from .constants import SQUARE_PLACES
from .public_api import PublicApi


class AssistedPeru(PublicApi):
    """A Peru of squares where every answer can be worked out by hand."""

    CASTILLA = Point(-80.5, -5.25)

    @asynccontextmanager
    async def assistant(self) -> AsyncGenerator[Client]:
        """Connected as any assistant does, over the network protocol."""
        async with (
            httpx2.AsyncClient(transport=httpx2.ASGITransport(self.application)) as web,
            Client(streamable_http_client("http://qhawaq.test/mcp", http_client=web)) as client,
        ):
            yield client

    async def ask(self, tool: str, arguments: dict[str, Any]) -> dict[str, Any]:
        async with self.assistant() as client:
            answer = await client.call_tool(tool, arguments)
        if answer.is_error or answer.structured_content is None:
            return {"error": " ".join(getattr(part, "text", "") for part in answer.content)}
        return answer.structured_content

    async def fill(self) -> None:
        places = [
            Place(code, list(PlaceLevel)[len(code) // 2 - 1], name, MultiPolygon([area]), *self.center_of(area))
            for code, (name, area) in SQUARE_PLACES.items()
        ]
        await PlaceRepository().save(places, dict.fromkeys(SQUARE_PLACES, 100))
        await self.fill_hazards()
        await self.fill_earthquakes()
        await self.fill_history()
        await self.fill_runs()
        self.save_terrain(self.LIMA)
        self.save_terrain(self.CASTILLA)
        await self.fill_forecast()

    @staticmethod
    def center_of(area: BaseGeometry) -> tuple[Point, str]:
        center = area.centroid
        return center, h3.latlng_to_cell(center.y, center.x, CELL_RESOLUTION)

    async def fill_hazards(self) -> None:
        tomorrow = self.today + timedelta(days=1)
        gullies = {4: box(-81, -5.5, -80, -4), 3: box(-81, -6, -80, -5.5), 2: box(-80, -5, -79.5, -4)}
        await self.save_levels(HazardKind.GULLY, self.today, gullies)
        await self.save_levels(HazardKind.RIVER_FLOOD, self.today, {1: box(-81, -5, -80, -4)})
        await self.save_levels(HazardKind.RIVER_FLOOD, tomorrow, {3: box(-81, -5.5, -80.75, -5)})
        await self.save_levels(HazardKind.WILDFIRE, self.today, {5: box(-73, -17, -71, -15)})
        await HazardCoverage().measure_pending()

    async def save_levels(self, kind: HazardKind, day: date, levels: Mapping[int, BaseGeometry]) -> None:
        zones = [HazardZone(f"Nivel {level}", level, "", "", None, None, [area]) for level, area in levels.items()]
        forecast_day = (day - self.today).days + 1
        await HazardRepository().save(HazardBulletin(kind, forecast_day, day, "", datetime.now(UTC), zones))

    async def fill_earthquakes(self) -> None:
        now = datetime.now(UTC)
        await EarthquakeRepository().save(
            [
                Earthquake(SeismicAgency.IGP, "callao", now, Point(-77.6, -12.1), 40, 4.5, "Callao"),
                Earthquake(SeismicAgency.IGP, "arequipa", now, Point(-72, -16), 90, 6.5, "Arequipa"),
                Earthquake(SeismicAgency.IGP, "piura", now - timedelta(days=10), Point(-80.5, -5.3), 30, 5.1, "Piura"),
                Earthquake(SeismicAgency.IGP, "old", now - timedelta(days=40), Point(-72, -16.5), 20, 7.0, "Camana"),
            ]
        )

    async def fill_history(self) -> None:
        cell = self.center_of(SQUARE_PLACES["200104"][1])[1]
        for days_ago, rain, highest in ((1, 5.0, 33.0), (2, 12.5, 31.0)):
            day = {
                "cell": [cell],
                "minimum_temperature_celsius": [22.0],
                "maximum_temperature_celsius": [highest],
                "precipitation_millimeters": [rain],
                "gully_level": [4],
            }
            await self.archive.save(
                f"cells/day={self.today - timedelta(days=days_ago)}/cells.parquet", pyarrow.table(day)
            )

    async def fill_runs(self) -> None:
        runs = CollectionRunRepository()
        now = datetime.now(UTC)
        for source in ("igp_earthquakes", "senamhi_gullies", "senamhi_river_floods", "noaa_gfs", "ign_boundaries"):
            await runs.record_success(source, now, now, 1, now)
        last_week = now - timedelta(days=7)
        await runs.record_success("senamhi_wildfires", last_week, last_week, 1, last_week)

    async def fill_forecast(self) -> None:
        """The same weather everywhere: 30 degrees at sea level, 12 millimeters a day and 36 kilometers per hour."""
        ground = numpy.zeros((ForecastGrid.latitudes().size, ForecastGrid.longitudes().size), numpy.float32)
        hours = numpy.zeros((len(FORECAST_HOURS), *ground.shape), numpy.float32)
        await ForecastStore(self.storage).save(
            ForecastRun(
                issued_at=datetime.combine(self.today, time(0), UTC),
                hours=list(FORECAST_HOURS),
                temperature_celsius=hours + 30,
                wind_east_meters_per_second=hours + 10,
                wind_north_meters_per_second=hours,
                precipitation_millimeters=hours + 1.5,
                altitude_meters=ground,
            )
        )
