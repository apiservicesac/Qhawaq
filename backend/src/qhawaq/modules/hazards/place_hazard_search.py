from __future__ import annotations

from datetime import date

import msgspec

from qhawaq.modules.places.errors import InvalidZoneError
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.shared.spatial_query import SpatialQuery

from .constants import SMALLEST_SHARE_PERCENT
from .hazard_kind import HazardKind
from .place_hazard import PlaceHazard


class PlaceHazardSearch:
    """Which places a hazard touches and how much of each, from what was measured by district."""

    async def has_bulletin(self, kind: HazardKind, day: date) -> bool:
        rows = await SpatialQuery.rows(
            "SELECT 1 FROM hazard_bulletins WHERE kind = $1 AND valid_on = $2 AND measured_at IS NOT NULL LIMIT 1",
            kind.value,
            day,
        )
        return bool(rows)

    async def touched(
        self, kind: HazardKind, day: date, level: PlaceLevel, inside: str, minimum_level: int
    ) -> list[PlaceHazard]:
        """The worst first: by the highest level and, among equals, by how much it covers."""
        if len(inside) > level.code_length:
            raise InvalidZoneError(f"The place {inside} is smaller than a {level}")
        rows = await SpatialQuery.rows(
            """
            WITH covered AS (
                SELECT left(district, $4) AS code, level, sum(square_kilometers) AS square_kilometers
                FROM hazard_coverage
                WHERE starts_with(district, $5) AND bulletin_id = (
                    SELECT id FROM hazard_bulletins WHERE kind = $1 AND valid_on = $2 AND measured_at IS NOT NULL
                    ORDER BY forecast_day, collected_at DESC LIMIT 1)
                GROUP BY 1, 2
            ), shares AS (
                SELECT place.code, place.name, covered.level,
                       least(100, round((100 * covered.square_kilometers / place.square_kilometers)::numeric, 1))::float
                           AS percent
                FROM covered JOIN places AS place ON place.code = covered.code
            )
            SELECT code, name,
                   concat_ws(', ',
                       (SELECT name FROM places WHERE code = left(shares.code, 4) AND length(shares.code) > 4),
                       (SELECT name FROM places WHERE code = left(shares.code, 2) AND length(shares.code) > 2)
                   ) AS inside,
                   json_agg(json_build_object('level', level, 'percent', percent) ORDER BY level DESC)::text AS shares
            FROM shares WHERE percent >= $6
            GROUP BY code, name
            HAVING max(level) >= $3
            ORDER BY max(level) DESC, sum(percent) FILTER (WHERE level >= $3) DESC, code
            """,
            kind.value,
            day,
            minimum_level,
            level.code_length,
            inside,
            SMALLEST_SHARE_PERCENT,
        )
        return [msgspec.convert({**row, "shares": msgspec.json.decode(row["shares"])}, PlaceHazard) for row in rows]
