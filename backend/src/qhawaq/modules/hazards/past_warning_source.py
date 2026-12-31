from __future__ import annotations

import logging

from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.past_source import PastSource
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .bulletin_archive import BulletinArchive
from .constants import WEATHER_WARNING_LAYER
from .daily_warnings import DailyWarnings
from .repository import HazardRepository
from .warning_index import WarningIndex


class PastWarningSource(PastSource):
    """One bulletin for each past day with the weather warnings that were in force. The zones are
    downloaded day by day, because those of a year do not fit in memory, and dated when the day
    began, so that the bulletin of today stays the latest."""

    name = "past weather warnings"

    def __init__(
        self,
        service: SenamhiMapService,
        parsing: ParsingProcess,
        hazards: HazardRepository,
        archive: BulletinArchive,
    ) -> None:
        self.service = service
        self.hazards = hazards
        self.archive = archive
        self.warnings = DailyWarnings(service, parsing)
        self.log = logging.getLogger(__name__)

    async def collect(self, period: Period) -> int:
        stored = await self.hazards.days(WEATHER_WARNING_LAYER.kind)
        missing = [day for day in reversed(period.days()) if day not in stored]
        if not missing:
            return 0
        charts = await WarningIndex(self.service).between(missing[-1], missing[0])
        self.log.info("%d maps of warnings found", len(charts))
        records = 0
        for day in missing:
            bulletin = await self.warnings.bulletin(
                day, [chart for chart in charts if chart.is_in_force(day)], PeruTime.start_of(day)
            )
            await self.archive.save(bulletin)
            await self.hazards.save(bulletin)
            self.log.info("%s had %d zones", day, len(bulletin.zones))
            records += len(bulletin.zones)
        return records
