from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.modules.sources.parsing_process import ParsingProcess

from .exporter import Exporter
from .router import DownloadsController


class DownloadsModule(Module):
    name = "downloads"
    provides = (Exporter,)
    requires = (ArchiveStorage,)

    def __init__(self) -> None:
        self.routers = (DownloadsController(ZoneReader(PlaceRepository())).router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        ports.provide(Exporter, Exporter(ports.get(ArchiveStorage), ParsingProcess()))

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        return (Ports.of(app).get(Exporter),)
