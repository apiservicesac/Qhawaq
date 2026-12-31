from __future__ import annotations

from datetime import date, timedelta
import logging
from pathlib import Path

from dooservice_kernel.config import Config
from dooservice_kernel.logging import LoggingSetup

from qhawaq.database import QhawaqDatabase
from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.config import ArchiveConfig
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.forecast.constants import PAST_DAY_HOURS
from qhawaq.modules.forecast.gfs_service import GfsService
from qhawaq.modules.hazards.bulletin_archive import BulletinArchive
from qhawaq.modules.hazards.cell_level_archive import CellLevelArchive
from qhawaq.modules.hazards.past_warning_source import PastWarningSource
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.observations.past_airport_source import PastAirportSource
from qhawaq.modules.observations.repository import ObservationRepository
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.modules.summaries.constants import LONGEST_HISTORY_DAYS
from qhawaq.modules.summaries.daily_summary import DailySummary
from qhawaq.modules.summaries.past_collector import PastCollector
from qhawaq.modules.summaries.past_weather_source import PastWeatherSource
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime


class PastCollection:
    """Runs the collection of past days beside the service, with its same database and archive."""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.downloader = Downloader()
        self.parsing = ParsingProcess()

    async def run(self, start: date, end: date | None) -> None:
        period = Period.of(start, end or PeruTime.today() - timedelta(days=1), LONGEST_HISTORY_DAYS)
        LoggingSetup.configure(self.config.server.debug, self.config.server.log_format == "json")
        logging.getLogger("httpx2").setLevel(logging.WARNING)
        engine = QhawaqDatabase(self.config.database.url).engine
        await engine.init()
        try:
            await self.collector().collect(period)
        finally:
            await self.parsing.stop()
            await self.downloader.stop()
            await engine.close()

    def collector(self) -> PastCollector:
        archive = TableArchive(ArchiveStorage(Path(self.config.section(ArchiveConfig).directory)))
        forecasts, cells = CellForecastArchive(archive), CellRepository()
        summary = DailySummary(archive, cells, forecasts, CellLevelArchive(archive), EarthquakeRepository())
        return PastCollector(
            [
                PastAirportSource(self.downloader, ObservationRepository()),
                PastWeatherSource(GfsService(self.downloader, self.parsing, PAST_DAY_HOURS), forecasts, cells, summary),
                PastWarningSource(
                    SenamhiMapService(self.downloader), self.parsing, HazardRepository(), BulletinArchive(archive)
                ),
            ]
        )
