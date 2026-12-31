from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.config import Config
from dooservice_kernel.periodic import Periodic
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI

from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.modules.sources.config import SourcesConfig
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.sources.source_catalog import SourceCatalog

from .bulletin_archive import BulletinArchive
from .bulletin_collector import BulletinCollector
from .bulletin_upkeep import BulletinUpkeep
from .cell_level_archive import CellLevelArchive
from .constants import SECONDS_BETWEEN_MEASURINGS, SECONDS_BETWEEN_UPKEEPS
from .hazard_coverage import HazardCoverage
from .hazard_search import HazardSearch
from .hazard_source import GullySource, RiverFloodSource, WeatherWarningSource, WildfireSource
from .place_hazard_search import PlaceHazardSearch
from .repository import HazardRepository
from .router import HazardsController
from .warning_collector import WarningCollector


class HazardsModule(Module):
    name = "hazards"
    orm_model_modules = ("qhawaq.modules.hazards.models",)
    requires = (SourceCatalog, Downloader, ParsingProcess, TableArchive)

    def __init__(self) -> None:
        self.routers = (HazardsController(HazardSearch(), PlaceHazardSearch(), ZoneReader(PlaceRepository())).router,)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        service, parsing = SenamhiMapService(ports.get(Downloader)), ports.get(ParsingProcess)
        hazards, archive = HazardRepository(), BulletinArchive(ports.get(TableArchive))
        bulletins = BulletinCollector(service, parsing, hazards, archive)
        ports.get(SourceCatalog).register(
            WeatherWarningSource(WarningCollector(service, parsing, hazards, archive)),
            GullySource(bulletins),
            WildfireSource(bulletins),
            RiverFloodSource(bulletins),
        )

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        ports = Ports.of(app)
        config: Config = app.state.config
        if not config.section(SourcesConfig).collect:
            return ()
        archive = ports.get(TableArchive)
        upkeep = BulletinUpkeep(
            HazardRepository(),
            BulletinArchive(archive),
            CellLevelArchive(archive),
            CellRepository(),
            ports.get(ParsingProcess),
        )
        return (
            Periodic("bulletin upkeep", upkeep.run, every=SECONDS_BETWEEN_UPKEEPS, first_after=60),
            Periodic(
                "hazard coverage", HazardCoverage().measure_pending, every=SECONDS_BETWEEN_MEASURINGS, first_after=5
            ),
        )
