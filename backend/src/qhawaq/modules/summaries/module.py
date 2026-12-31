from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.config import Config
from dooservice_kernel.periodic import Periodic
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Listener, Module
from fastapi import FastAPI

from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.hazards.cell_level_archive import CellLevelArchive
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.config import SourcesConfig

from .constants import SECONDS_BETWEEN_SUMMARIES
from .country_controller import CountryController
from .daily_summary import DailySummary
from .router import HistoryController


class SummariesModule(Module):
    name = "summaries"
    requires = (TableArchive,)

    def __init__(self) -> None:
        self.routers = (HistoryController().router, CountryController().router)

    def listeners(self, app: FastAPI) -> Sequence[Listener]:
        config: Config = app.state.config
        if not config.section(SourcesConfig).collect:
            return ()
        archive = Ports.of(app).get(TableArchive)
        summary = DailySummary(
            archive,
            CellRepository(),
            CellForecastArchive(archive),
            CellLevelArchive(archive),
            EarthquakeRepository(),
        )
        return (Periodic("daily summary", summary.write_recent, every=SECONDS_BETWEEN_SUMMARIES, first_after=300),)
