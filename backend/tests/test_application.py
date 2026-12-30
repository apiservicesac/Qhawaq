from __future__ import annotations

from dooservice_kernel.config import Config
from dooservice_kernel.sections import DatabaseConfig, SessionConfig
from httpx import ASGITransport, AsyncClient

from qhawaq.application import QhawaqApplication

from .temporary_database import TemporaryDatabase


class TestApplication:
    async def test_starts_on_an_empty_database_and_is_ready(self) -> None:
        async with TemporaryDatabase() as database:
            config = Config(SessionConfig(secret="only-for-tests"), database=DatabaseConfig(url=database.url))
            application = QhawaqApplication(config).build()
            async with (
                application.router.lifespan_context(application),
                AsyncClient(transport=ASGITransport(application), base_url="http://qhawaq.test") as client,
            ):
                response = await client.get("/health/ready")

            assert response.status_code == 200
            assert response.json() == {"status": "ready", "checks": {"database": "ok"}}
