from __future__ import annotations

from datetime import UTC, datetime, time
import logging

from dooservice_kernel.errors import DomainError

from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.forecast.forecast_cycle import ForecastCycle
from qhawaq.modules.forecast.gfs_service import GfsService
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.sources.past_source import PastSource
from qhawaq.shared.period import Period

from .daily_summary import DailySummary


class PastWeatherSource(PastSource):
    """The weather of each past day, from the forecast issued as it began. Each day is summarized
    as soon as it arrives, the last ones first."""

    name = "past weather"

    def __init__(
        self, service: GfsService, forecasts: CellForecastArchive, cells: CellRepository, summary: DailySummary
    ) -> None:
        self.service = service
        self.forecasts = forecasts
        self.cells = cells
        self.summary = summary
        self.log = logging.getLogger(__name__)

    async def collect(self, period: Period) -> int:
        cells = await self.cells.all()
        records = 0
        for day in reversed(period.days()):
            cycle = ForecastCycle(datetime.combine(day, time.min, UTC))
            try:
                if not self.forecasts.holds(cycle.issued_at):
                    await self.forecasts.save(await self.service.read(cycle), cells)
                    records += 1
            except* DomainError as errors:
                self.log.warning("The weather of %s did not arrive: %s", day, errors.exceptions[0])
            await self.summary.write([day])
            self.log.info("%s is summarized", day)
        return records
