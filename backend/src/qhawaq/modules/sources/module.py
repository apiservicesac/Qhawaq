from __future__ import annotations

from collections.abc import Sequence
from datetime import timedelta
import logging

from dooservice_kernel.config import Config
from dooservice_kernel.periodic import Periodic
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI

from .config import SourcesConfig
from .downloader import Downloader
from .parsing_process import ParsingProcess
from .repository import CollectionRunRepository
from .router import SourcesController
from .run_cleanup import RunCleanup
from .server_visits import ServerVisits
from .source_catalog import SourceCatalog
from .source_collector import SourceCollector
from .visit_schedule import VisitSchedule


class SourcesModule(Module):
    name = "sources"
    orm_model_modules = ("qhawaq.modules.sources.models",)
    config_sections = (SourcesConfig,)
    provides = (SourceCatalog, Downloader, ParsingProcess)

    SECONDS_BETWEEN_CHECKS = 20
    SECONDS_BETWEEN_CLEANUPS = 86400

    def __init__(self) -> None:
        self.runs = CollectionRunRepository()
        self.routers = (SourcesController(self.runs).router,)

    async def on_startup(self, app: FastAPI) -> None:
        logging.getLogger("httpx2").setLevel(logging.WARNING)
        ports = Ports.of(app)
        ports.provide(SourceCatalog, SourceCatalog())
        ports.provide(Downloader, Downloader())
        ports.provide(ParsingProcess, ParsingProcess())

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        ports = Ports.of(app)
        config: Config = app.state.config
        settings = config.section(SourcesConfig)
        tools: tuple[Listener, ...] = (ports.get(Downloader), ports.get(ParsingProcess))
        if not settings.collect:
            return tools
        return (*tools, *self.visits(ports.get(SourceCatalog)), self.cleanup(settings.keep_runs_days))

    def visits(self, catalog: SourceCatalog) -> list[Periodic]:
        collector = SourceCollector(self.runs)
        schedule = VisitSchedule()
        return [
            Periodic(
                f"visits to {server}",
                ServerVisits(sources, self.runs, collector, schedule).visit_due,
                every=self.SECONDS_BETWEEN_CHECKS,
            )
            for server, sources in catalog.by_server().items()
        ]

    def cleanup(self, keep_days: int) -> Periodic:
        cleanup = RunCleanup(self.runs, timedelta(days=keep_days))
        return Periodic("old collection runs", cleanup.forget_old, every=self.SECONDS_BETWEEN_CLEANUPS)
