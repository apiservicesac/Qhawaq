from __future__ import annotations

import asyncio
from datetime import date

from dooservice_kernel.command_line import CommandLine
import uvicorn

from qhawaq.application import QhawaqApplication
from qhawaq.database import QhawaqDatabase
from qhawaq.modules.catalog import ModuleCatalog
from qhawaq.modules.geoserver.config import GeoserverConfig
from qhawaq.modules.geoserver.geoserver_service import GeoserverService
from qhawaq.modules.geoserver.layer_publisher import LayerPublisher
from qhawaq.modules.layers.constants import LAYERS
from qhawaq.past_collection import PastCollection
from qhawaq.settings import QhawaqSettings


class QhawaqCommandLine(CommandLine):
    def __init__(self) -> None:
        super().__init__("qhawaq", ModuleCatalog.enabled(), QhawaqSettings.load)
        self.app.command(self.serve)
        self.app.command(self.migrate)
        self.app.command(self.publish_layers)
        self.app.command(self.collect_past)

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

    def publish_layers(self) -> None:
        """Create the layers and their styles in GeoServer again, and stop."""
        asyncio.run(self.publish(self.load_config().section(GeoserverConfig)))

    def collect_past(self, start: date, end: date | None = None) -> None:
        """Bring what the agencies still have of past days, up to yesterday, and stop."""
        asyncio.run(PastCollection(self.load_config()).run(start, end))

    async def publish(self, config: GeoserverConfig) -> None:
        geoserver = GeoserverService(config)
        try:
            await LayerPublisher(geoserver, config.database_url).publish(LAYERS)
        finally:
            await geoserver.close()
