from __future__ import annotations

from datetime import date

from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService

from .bulletin_reader import BulletinReader
from .constants import HIGHEST_NUMBER, UNUSED_NUMBERS_AT_THE_END, WEATHER_WARNING_LAYER
from .warning_chart import WarningChart


class WarningIndex:
    """Finds the maps of past weather warnings by their dates alone, without their zones.
    SENAMHI numbers the warnings from 1 each year, with a map for each day they last."""

    def __init__(self, service: SenamhiMapService) -> None:
        self.service = service
        self.reader = BulletinReader(WEATHER_WARNING_LAYER)

    async def between(self, start: date, end: date) -> list[WarningChart]:
        charts = await self.still_in_force(start)
        for year in range(start.year, end.year + 1):
            charts.extend(await self.of_year(year))
        return charts

    async def of_year(self, year: int) -> list[WarningChart]:
        found: list[WarningChart] = []
        number, last = 1, 0
        while number - last <= UNUSED_NUMBERS_AT_THE_END:
            charts = await self.of_warning(number, year)
            if charts:
                last = number
            found.extend(charts)
            number += 1
        return found

    async def still_in_force(self, day: date) -> list[WarningChart]:
        """The warnings of the year before that had not ended, from the last one back."""
        found: list[WarningChart] = []
        for number in range(HIGHEST_NUMBER, 0, -1):
            charts = await self.of_warning(number, day.year - 1)
            if charts and not any(chart.is_in_force(day) for chart in charts):
                break
            found.extend(charts)
        return found

    async def of_warning(self, number: int, year: int) -> list[WarningChart]:
        found: list[WarningChart] = []
        while chart := await self.chart(number, len(found) + 1, year):
            found.append(chart)
        return found

    async def chart(self, number: int, position: int, year: int) -> WarningChart | None:
        content = await self.service.read(
            WEATHER_WARNING_LAYER.layer, WEATHER_WARNING_LAYER.signature_columns(), f"qry:{number}_{position}_{year}"
        )
        zones = self.reader.read(content).zones
        periods = frozenset((zone.starts_at, zone.ends_at) for zone in zones if zone.starts_at and zone.ends_at)
        return WarningChart(number, position, year, periods) if periods else None
