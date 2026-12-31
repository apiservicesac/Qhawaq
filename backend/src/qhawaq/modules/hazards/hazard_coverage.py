from __future__ import annotations

from qhawaq.shared.spatial_query import SpatialQuery


class HazardCoverage:
    """Measures how much of each district every level of a bulletin covers. It takes seconds,
    so it is done once for each bulletin and not each time somebody asks."""

    async def measure_pending(self) -> None:
        """Bulletins that arrive before the districts and their areas wait for them."""
        pending = await SpatialQuery.rows(
            """
            SELECT id FROM hazard_bulletins
            WHERE measured_at IS NULL
              AND EXISTS (SELECT FROM places WHERE level = 'district' AND square_kilometers IS NOT NULL)
            ORDER BY collected_at
            """
        )
        for bulletin in pending:
            await self.measure(bulletin["id"])

    async def measure(self, identifier: object) -> None:
        await SpatialQuery.rows(
            """
            WITH measured AS (
                UPDATE hazard_bulletins SET measured_at = now() WHERE id = $1 AND measured_at IS NULL RETURNING id
            )
            INSERT INTO hazard_coverage (bulletin_id, district, level, square_kilometers)
            SELECT measured.id, place.code, zone.level,
                   sum(CASE WHEN ST_Covers(area.area, place.area) THEN 1
                            ELSE ST_Area(ST_Intersection(area.area, place.area)) / ST_Area(place.area) END)
                       * max(place.square_kilometers)
            FROM measured
            JOIN hazard_zones AS zone ON zone.bulletin_id = measured.id
            JOIN hazard_areas AS area ON area.zone_id = zone.id
            JOIN places AS place ON place.level = 'district' AND ST_Intersects(area.area, place.area)
            GROUP BY measured.id, place.code, zone.level
            RETURNING id
            """,
            identifier,
        )
