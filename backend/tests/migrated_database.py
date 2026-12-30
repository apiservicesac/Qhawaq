from __future__ import annotations

from types import TracebackType
from typing import Self

from tortoise import Tortoise

from qhawaq.database import QhawaqDatabase
from qhawaq.modules.catalog import ModuleCatalog

from .temporary_database import TemporaryDatabase


class MigratedDatabase(TemporaryDatabase):
    """A temporary database with every table, open for the models."""

    async def __aenter__(self) -> Self:
        await super().__aenter__()
        await QhawaqDatabase(self.url).migrate()
        models = [name for module in ModuleCatalog.enabled() for name in module.orm_model_modules]
        await Tortoise.init(db_url=self.url, modules={"models": models})
        return self

    async def __aexit__(
        self,
        error_type: type[BaseException] | None,
        error: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await Tortoise.close_connections()
        await super().__aexit__(error_type, error, traceback)
