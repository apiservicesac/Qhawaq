from __future__ import annotations

from dooservice_kernel.db import DatabaseEngine
from dooservice_kernel.migrations import MigrationRunner
from dooservice_kernel.registry import ModuleRegistry

from qhawaq.application import QhawaqApplication
from qhawaq.modules.catalog import ModuleCatalog


class QhawaqDatabase:
    def __init__(self, url: str) -> None:
        self.engine = DatabaseEngine(
            url,
            ModuleRegistry(ModuleCatalog.enabled()).orm_model_modules(),
            QhawaqApplication.PROFILE.migrations,
        )

    async def migrate(self) -> None:
        await MigrationRunner(self.engine).ensure_schema()
