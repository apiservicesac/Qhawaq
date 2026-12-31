from __future__ import annotations

from datetime import date

from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService

from .bulletin_reader import BulletinReader
from .constants import (
    ENDED_WARNINGS_IN_A_ROW,
    HIGHEST_NUMBER,
    LONGEST_WARNING,
    UNUSED_NUMBERS_AT_THE_END,
    WEATHER_WARNING_LAYER,
)
from .warning_chart import WarningChart


class WarningIndex:
    """Finds the maps of the weather warnings by their dates alone, without their zones.
    SENAMHI numbers the warnings from 1 each year, with a map for each day they last."""

    def __init__(self, service: SenamhiMapService) -> None:
        self.service = service
        self.reader = BulletinReader(WEATHER_WARNING_LAYER)

    async def between(self, start: date, end: date) -> list[WarningChart]:
        charts = await self.not_ended_of(start.year - 1, start)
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

    async def not_ended(self, day: date) -> list[WarningChart]:
        """The warnings that last until that day or later. In January some are of the year before."""
        years = {day.year, (day - LONGEST_WARNING).year}
        return [chart for year in sorted(years) for chart in await self.not_ended_of(year, day)]

    async def not_ended_of(self, year: int, day: date) -> list[WarningChart]:
        """From the last number back. A warning can end before another with a lower number, so
        the search stops after many that ended and not at the first one."""
        found: list[WarningChart] = []
        number, ended = await self.last_number(year), 0
        while number > 0 and ended < ENDED_WARNINGS_IN_A_ROW:
            charts = await self.of_warning(number, year)
            if any(chart.last_day() >= day for chart in charts):
                found.extend(charts)
                ended = 0
            else:
                ended += 1
            number -= 1
        return found

    async def last_number(self, year: int) -> int:
        """Halves the numbers of the year until only the last used one is left."""
        used, unused = 0, HIGHEST_NUMBER
        while unused - used > 1:
            middle = (used + unused) // 2
            number = await self.next_used(middle, year)
            if number is None:
                unused = middle
            else:
                used = number
        return used

    async def next_used(self, number: int, year: int) -> int | None:
        for candidate in range(number, number + UNUSED_NUMBERS_AT_THE_END + 1):
            if await self.chart(candidate, 1, year):
                return candidate
        return None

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
        return WarningChart(number, position, year, self.reader.signature(content), periods) if periods else None
