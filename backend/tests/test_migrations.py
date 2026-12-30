from __future__ import annotations

from tortoise import Tortoise

from qhawaq.database import QhawaqDatabase
from qhawaq.modules.catalog import ModuleCatalog

from .temporary_database import TemporaryDatabase


class TestMigrations:
    POSTGIS_INSTALLED = "SELECT EXISTS (SELECT FROM pg_extension WHERE extname = 'postgis')"

    COLUMNS = """
        SELECT array_agg(concat_ws(' ', table_name, column_name, udt_name, character_maximum_length, is_nullable)
                         ORDER BY table_name, column_name)
        FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name <> 'tortoise_migrations'
    """
    CONSTRAINTS = """
        SELECT array_agg(conrelid::regclass || ' ' || pg_get_constraintdef(oid)
                         ORDER BY conrelid::regclass::text, pg_get_constraintdef(oid))
        FROM pg_constraint
        WHERE connamespace = 'public'::regnamespace AND conrelid::regclass::text <> 'tortoise_migrations'
    """

    async def test_enable_postgis_and_can_run_again(self) -> None:
        async with TemporaryDatabase() as database:
            assert await database.fetch_value(self.POSTGIS_INSTALLED) is False

            await QhawaqDatabase(database.url).migrate()
            await QhawaqDatabase(database.url).migrate()

            assert await database.fetch_value(self.POSTGIS_INSTALLED) is True

    async def test_create_the_same_tables_the_models_describe(self) -> None:
        async with TemporaryDatabase() as migrated, TemporaryDatabase() as generated:
            await QhawaqDatabase(migrated.url).migrate()
            models = [name for module in ModuleCatalog.enabled() for name in module.orm_model_modules]
            await generated.fetch_value("CREATE EXTENSION postgis")
            await Tortoise.init(db_url=generated.url, modules={"models": models})
            await Tortoise.generate_schemas()
            await Tortoise.close_connections()

            assert await migrated.fetch_value(self.COLUMNS) == await generated.fetch_value(self.COLUMNS)
            assert await migrated.fetch_value(self.CONSTRAINTS) == await generated.fetch_value(self.CONSTRAINTS)
