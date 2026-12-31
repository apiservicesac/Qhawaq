from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime
from hashlib import sha256

from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService
from qhawaq.shared.peru_time import PeruTime

from .bulletin_reader import BulletinReader
from .constants import WEATHER_WARNING_LAYER
from .hazard_bulletin import HazardBulletin
from .hazard_zone import HazardZone
from .warning_chart import WarningChart


class DailyWarnings:
    """Joins in one bulletin the zones of every weather warning in force on a day."""

    def __init__(self, service: SenamhiMapService, parsing: ParsingProcess) -> None:
        self.service = service
        self.parsing = parsing
        self.reader = BulletinReader(WEATHER_WARNING_LAYER)

    def signature(self, charts: Sequence[WarningChart]) -> str:
        """Changes when a warning is added, corrected or withdrawn."""
        return sha256("\n".join(sorted(f"{chart.view()} {chart.signature}" for chart in charts)).encode()).hexdigest()

    async def bulletin(self, day: date, charts: Sequence[WarningChart], collected_at: datetime) -> HazardBulletin:
        return HazardBulletin(
            kind=WEATHER_WARNING_LAYER.kind,
            forecast_day=WEATHER_WARNING_LAYER.forecast_day,
            valid_on=day,
            signature=self.signature(charts),
            collected_at=collected_at,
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
