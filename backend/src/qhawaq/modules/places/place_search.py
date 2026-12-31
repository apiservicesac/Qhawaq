from __future__ import annotations

from unicodedata import combining, normalize

import msgspec
from shapely import Point

from qhawaq.shared.constants import COORDINATE_SYSTEM
from qhawaq.shared.spatial_query import SpatialQuery

from .constants import PLACE_COLUMNS
from .errors import OutsidePeruError, PlaceNotFoundError
from .found_place import FoundPlace
from .place_level import PlaceLevel


class PlaceSearch:
    async def search(self, level: PlaceLevel | None, name: str, inside: str) -> list[FoundPlace]:
        rows = await SpatialQuery.rows(
            f"""
            SELECT {PLACE_COLUMNS} FROM places
            WHERE ($1::text IS NULL OR level = $1) AND starts_with(code, $2) AND code <> $2
              AND position($3 IN translate(lower(name), 'áéíóúüñ', 'aeiouun')) > 0
            ORDER BY code
            """,
            level.value if level else None,
            inside,
            self.plain(name),
        )
        return msgspec.convert(rows, list[FoundPlace])

    async def get(self, code: str) -> FoundPlace:
        rows = await SpatialQuery.rows(f"SELECT {PLACE_COLUMNS} FROM places WHERE code = $1", code)
        if not rows:
            raise PlaceNotFoundError(f"No place has the code {code}")
        return msgspec.convert(rows[0], FoundPlace)

    async def at(self, point: Point) -> list[FoundPlace]:
        """The department, the province and the district of a point."""
        rows = await SpatialQuery.rows(
            f"""
            SELECT {PLACE_COLUMNS} FROM places
            WHERE ST_Covers(area, ST_SetSRID(ST_MakePoint($1, $2), {COORDINATE_SYSTEM})) ORDER BY length(code)
            """,
            point.x,
            point.y,
        )
        if not rows:
            raise OutsidePeruError(f"Latitude {point.y}, longitude {point.x} is not in Peru")
        return msgspec.convert(rows, list[FoundPlace])

    def plain(self, name: str) -> str:
        """In lower case and without accents, as the query compares it."""
        return "".join(letter for letter in normalize("NFD", name.lower()) if not combining(letter))
