from __future__ import annotations

from pathlib import Path

from dooservice_kernel.config import Config
from dooservice_kernel.sections import DatabaseConfig, SessionConfig
from httpx import ASGITransport, AsyncClient

from qhawaq.application import QhawaqApplication
from qhawaq.modules.archive.config import ArchiveConfig
from qhawaq.modules.sources.config import SourcesConfig

from .temporary_database import TemporaryDatabase


class TestApplication:
    async def test_starts_on_an_empty_database_and_is_ready(self, tmp_path: Path) -> None:
        async with TemporaryDatabase() as database:
            config = Config(
                SessionConfig(secret="only-for-tests"),
                database=DatabaseConfig(url=database.url),
                sections=(SourcesConfig(collect=False), ArchiveConfig(directory=str(tmp_path))),
            )
            application = QhawaqApplication(config).build()
            async with (
                application.router.lifespan_context(application),
                AsyncClient(transport=ASGITransport(application), base_url="http://qhawaq.test") as client,
            ):
                response = await client.get("/health/ready")
                sources = await client.get("/v1/sources")

            assert response.status_code == 200
            assert response.json() == {"status": "ready", "checks": {"database": "ok"}}
            assert {source["name"]: source["state"] for source in sources.json()} == dict.fromkeys(
                (
                    "ign_boundaries",
                    "terrain_cells",
                    "senamhi_weather_warnings",
                    "senamhi_gullies",
                    "senamhi_wildfires",
                    "senamhi_river_floods",
                    "senamhi_stations",
                    "igp_earthquakes",
                    "usgs_earthquakes",
                    "noaa_gfs",
                    "noaa_metar",
                    "nasa_eonet",
                ),
                "waiting",
            )
