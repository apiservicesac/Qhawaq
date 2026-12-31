from __future__ import annotations

from collections.abc import Mapping
from datetime import date
from typing import Any

from shapely import Point, from_wkb, to_wkb
from shapely.geometry.base import BaseGeometry

from qhawaq.shared.constants import COORDINATE_SYSTEM
from qhawaq.shared.peru_time import PeruTime
from qhawaq.shared.spatial_query import SpatialQuery

from .hazard_kind import HazardKind
from .point_hazard import PointHazard


class HazardSearch:
    """Reads the bulletins of the database. Of those about the same day, the nearest one holds."""

    async def bulletins(self) -> list[dict[str, Any]]:
        return await SpatialQuery.rows(
            """
            SELECT bulletin.kind, valid_on, forecast_day, collected_at,
                   coalesce(array_agg(DISTINCT level ORDER BY level) FILTER (WHERE level IS NOT NULL), '{}') AS levels
            FROM hazard_bulletins AS bulletin
            LEFT JOIN hazard_zones AS zone ON zone.bulletin_id = bulletin.id
            WHERE valid_on >= $1
            GROUP BY bulletin.id
            ORDER BY bulletin.kind, valid_on, forecast_day
            """,
            PeruTime.today(),
        )

    async def days(self) -> dict[HazardKind, list[date]]:
        """The days each hazard has a bulletin of."""
        rows = await SpatialQuery.rows(
            "SELECT kind, array_agg(DISTINCT valid_on ORDER BY valid_on) AS days FROM hazard_bulletins GROUP BY kind"
        )
        return {HazardKind(row["kind"]): row["days"] for row in rows}

    async def areas(
        self, kind: HazardKind, day: date, zone: BaseGeometry, minimum_level: int
    ) -> list[tuple[BaseGeometry, Mapping[str, object]]]:
        rows = await SpatialQuery.rows(
            f"""
            SELECT area.area, zone.level, zone.label, zone.description, zone.advice, zone.starts_at, zone.ends_at
            FROM hazard_areas AS area
            JOIN hazard_zones AS zone ON zone.id = area.zone_id
            WHERE zone.bulletin_id = (
                    SELECT id FROM hazard_bulletins WHERE kind = $1 AND valid_on = $2
                    ORDER BY forecast_day, collected_at DESC LIMIT 1)
              AND coalesce(zone.level, $4) >= $4
              AND ST_Intersects(area.area, ST_GeomFromWKB($3, {COORDINATE_SYSTEM}))
            ORDER BY zone.level, area.id
            """,
            kind.value,
            day,
            to_wkb(zone),
            minimum_level,
        )
        return [(from_wkb(row.pop("area")), row) for row in rows]

    async def at(self, point: Point, since: date) -> list[PointHazard]:
        rows = await SpatialQuery.rows(
            f"""
            WITH nearest AS (
                SELECT DISTINCT ON (kind, valid_on) id, kind, valid_on, collected_at
                FROM hazard_bulletins WHERE valid_on >= $3
                ORDER BY kind, valid_on, forecast_day, collected_at DESC)
            SELECT DISTINCT ON (nearest.kind, valid_on)
                   nearest.kind, valid_on, collected_at, touching.label, level, description, advice
            FROM nearest
            LEFT JOIN (
                SELECT zone.* FROM hazard_areas AS area
                JOIN hazard_zones AS zone ON zone.id = area.zone_id
                WHERE ST_Covers(area.area, ST_SetSRID(ST_MakePoint($1, $2), {COORDINATE_SYSTEM}))
            ) AS touching ON touching.bulletin_id = nearest.id
            ORDER BY nearest.kind, valid_on, level DESC NULLS LAST
            """,
            point.x,
            point.y,
            since,
        )
        return [
            PointHazard(
                kind=HazardKind(row["kind"]),
                valid_on=row["valid_on"],
                collected_at=row["collected_at"],
                level=0 if row["label"] is None else row["level"],
                label=row["label"] or "",
                description=row["description"] or "",
                advice=row["advice"] or "",
            )
            for row in rows
        ]
