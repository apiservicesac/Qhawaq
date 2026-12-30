from __future__ import annotations

from pathlib import Path

from dooservice_kernel.config import Config
from dooservice_kernel.sections import DatabaseConfig, SessionConfig
from httpx import ASGITransport, AsyncClient

from qhawaq.application import QhawaqApplication
from qhawaq.modules.forecast.config import ForecastConfig
from qhawaq.modules.sources.config import SourcesConfig

from .temporary_database import TemporaryDatabase


class TestApplication:
    async def test_starts_on_an_empty_database_and_is_ready(self, tmp_path: Path) -> None:
        async with TemporaryDatabase() as database:
            config = Config(
                SessionConfig(secret="only-for-tests"),
                database=DatabaseConfig(url=database.url),
                sections=(SourcesConfig(collect=False), ForecastConfig(directory=str(tmp_path))),
            )
            application = QhawaqApplication(config).build()
            async with (
                application.router.lifespan_context(application),
                AsyncClient(transport=ASGITransport(application), base_url="http://qhawaq.test") as client,
            ):
                response = await client.get("/health/ready")
                sources = await client.get("/v1/fuentes")

            assert response.status_code == 200
            assert response.json() == {"status": "ready", "checks": {"database": "ok"}}
            assert {source["fuente"]: source["estado"] for source in sources.json()} == dict.fromkeys(
                (
                    "ign_limites",
                    "senamhi_avisos",
                    "senamhi_quebradas",
                    "senamhi_incendios",
                    "senamhi_crecidas",
                    "senamhi_estaciones",
                    "igp_sismos",
                    "usgs_sismos",
                    "noaa_gfs",
                    "noaa_metar",
                ),
                "sin_datos",
            )
