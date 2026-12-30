from __future__ import annotations

from qhawaq.database import QhawaqDatabase

from .temporary_database import TemporaryDatabase


class TestMigrations:
    POSTGIS_INSTALLED = "SELECT EXISTS (SELECT FROM pg_extension WHERE extname = 'postgis')"

    async def test_enable_postgis_and_can_run_again(self) -> None:
        async with TemporaryDatabase() as database:
            assert await database.fetch_value(self.POSTGIS_INSTALLED) is False

            await QhawaqDatabase(database.url).migrate()
            await QhawaqDatabase(database.url).migrate()

            assert await database.fetch_value(self.POSTGIS_INSTALLED) is True
