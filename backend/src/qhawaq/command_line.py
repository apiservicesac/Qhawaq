from __future__ import annotations

import asyncio

from dooservice_kernel.command_line import CommandLine
import uvicorn

from qhawaq.application import QhawaqApplication
from qhawaq.database import QhawaqDatabase
from qhawaq.modules.catalog import ModuleCatalog
from qhawaq.settings import QhawaqSettings


class QhawaqCommandLine(CommandLine):
    def __init__(self) -> None:
        super().__init__("qhawaq", ModuleCatalog.enabled(), QhawaqSettings.load)
        self.app.command(self.serve)
        self.app.command(self.migrate)

    @classmethod
    def main(cls) -> None:
        cls()()

    def serve(self) -> None:
        """Run the API and the background work of its modules."""
        config = self.load_config()
        uvicorn.run(
            QhawaqApplication(config).build(),
            host=config.server.host,
            port=config.server.port,
            log_config=None,
        )

    def migrate(self) -> None:
        """Apply the pending migrations and stop."""
        asyncio.run(QhawaqDatabase(self.load_config().database.url).migrate())
