from __future__ import annotations

from collections.abc import Sequence
from datetime import UTC, date, datetime, timedelta

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .bulletin_archive import BulletinArchive
from .constants import WEATHER_WARNING_LAYER
from .daily_warnings import DailyWarnings
from .repository import HazardRepository
from .warning_chart import WarningChart
from .warning_index import WarningIndex


class WarningCollector:
    """Keeps the weather warnings from yesterday to the last day that has one. They are read by
    their numbers: SENAMHI's layer of the current ones can be empty while some are in force."""

    def __init__(
        self,
        service: SenamhiMapService,
        parsing: ParsingProcess,
        hazards: HazardRepository,
        archive: BulletinArchive,
    ) -> None:
        self.index = WarningIndex(service)
        self.warnings = DailyWarnings(service, parsing)
        self.hazards = hazards
        self.archive = archive

    async def collect(self) -> Collection:
        today = PeruTime.today()
        yesterday = today - timedelta(days=1)
        charts = await self.index.not_ended(yesterday)
        records = {
            day: await self.collect_day(day, [chart for chart in charts if chart.is_in_force(day)])
            for day in Period(yesterday, await self.last_day(charts, today)).days()
        }
        return Collection(records[today], PeruTime.start_of(today))

    async def last_day(self, charts: Sequence[WarningChart], today: date) -> date:
        """The stored days count too, since their warnings may have been withdrawn."""
        stored = await self.hazards.days(WEATHER_WARNING_LAYER.kind)
        return max([today, *stored, *(chart.last_day() for chart in charts)])

    async def collect_day(self, day: date, charts: Sequence[WarningChart]) -> int:
        stored = await self.hazards.of_day(WEATHER_WARNING_LAYER, day)
        if stored is not None and stored.still_holds(self.warnings.signature(charts)):
            return await self.hazards.count_zones(stored)
        bulletin = await self.warnings.bulletin(day, charts, datetime.now(UTC))
        await self.archive.save(bulletin)
        await self.hazards.save(bulletin)
        return len(bulletin.zones)
