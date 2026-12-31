from __future__ import annotations

from collections.abc import Sequence
from datetime import date
import logging

from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.past_source import PastSource
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .bulletin_archive import BulletinArchive
from .bulletin_reader import BulletinReader
from .constants import WEATHER_WARNING_LAYER
from .hazard_bulletin import HazardBulletin
from .hazard_zone import HazardZone
from .repository import HazardRepository
from .warning_chart import WarningChart
from .warning_index import WarningIndex


class PastWarningSource(PastSource):
    """One bulletin for each past day with the weather warnings that were in force. The zones are
    downloaded day by day, because those of a year do not fit in memory."""

    name = "past weather warnings"

    def __init__(
        self,
        service: SenamhiMapService,
        parsing: ParsingProcess,
        hazards: HazardRepository,
        archive: BulletinArchive,
    ) -> None:
        self.service = service
        self.parsing = parsing
        self.hazards = hazards
        self.archive = archive
        self.reader = BulletinReader(WEATHER_WARNING_LAYER)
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
            bulletin = await self.bulletin(day, [chart for chart in charts if chart.is_in_force(day)])
            await self.archive.save(bulletin)
            await self.hazards.save(bulletin)
            self.log.info("%s had %d zones", day, len(bulletin.zones))
            records += len(bulletin.zones)
        return records

    async def bulletin(self, day: date, charts: Sequence[WarningChart]) -> HazardBulletin:
        """As if collected when the day began, so that the one of today stays the latest."""
        return HazardBulletin(
            kind=WEATHER_WARNING_LAYER.kind,
            forecast_day=WEATHER_WARNING_LAYER.forecast_day,
            valid_on=day,
            signature="",
            collected_at=PeruTime.start_of(day),
            zones=[zone for chart in charts for zone in await self.zones(chart, day)],
        )

    async def zones(self, chart: WarningChart, day: date) -> list[HazardZone]:
        """Only those of that day, and not the ones of another warning with the same number."""
        content = await self.service.read(WEATHER_WARNING_LAYER.layer, view=chart.view())
        start, end = PeruTime.range_of(day)
        return [
            zone
            for zone in (await self.parsing.run(self.reader.read, content)).zones
            if zone.starts_at and zone.ends_at and zone.starts_at < end and zone.ends_at > start
        ]
