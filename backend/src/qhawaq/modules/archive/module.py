from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from dooservice_kernel.config import Config
from dooservice_kernel.periodic import Periodic
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI

from qhawaq.modules.sources.config import SourcesConfig

from .archive_storage import ArchiveStorage
from .config import ArchiveConfig
from .constants import SECONDS_BETWEEN_ARCHIVINGS
from .daily_archiver import DailyArchiver
from .daily_dataset_catalog import DailyDatasetCatalog
from .table_archive import TableArchive


class ArchiveModule(Module):
    name = "archive"
    config_sections = (ArchiveConfig,)
    provides = (ArchiveStorage, TableArchive, DailyDatasetCatalog)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        config: Config = app.state.config
        storage = ArchiveStorage(Path(config.section(ArchiveConfig).directory))
        ports.provide(ArchiveStorage, storage)
        ports.provide(TableArchive, TableArchive(storage))
        ports.provide(DailyDatasetCatalog, DailyDatasetCatalog())

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        ports = Ports.of(app)
        config: Config = app.state.config
        if not config.section(SourcesConfig).collect:
            return ()
        archiver = DailyArchiver(ports.get(DailyDatasetCatalog), ports.get(TableArchive))
        return (Periodic("daily archive", archiver.archive_all, every=SECONDS_BETWEEN_ARCHIVINGS, first_after=60),)
