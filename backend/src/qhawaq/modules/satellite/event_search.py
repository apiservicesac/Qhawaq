from __future__ import annotations

from datetime import datetime

import msgspec
from shapely import Point

from qhawaq.shared.constants import COORDINATE_SYSTEM
from qhawaq.shared.spatial_query import SpatialQuery

from .found_event import FoundEvent


class EventSearch:
    """Reads the natural events, the newest first."""

    async def between(self, start: datetime, end: datetime) -> list[FoundEvent]:
        """Those that were going on at some moment of the period."""
        rows = await SpatialQuery.rows(
            """
            SELECT code, title, category, url, started_at, closed_at,
                   ST_Y(location) AS latitude, ST_X(location) AS longitude
            FROM natural_events
            WHERE started_at < $2 AND coalesce(closed_at, now()) >= $1
            ORDER BY started_at DESC
            """,
            start,
            end,
        )
        return msgspec.convert(rows, list[FoundEvent])

    async def around(self, point: Point, kilometers: int, start: datetime, end: datetime) -> list[FoundEvent]:
        """Those that started in the period."""
        rows = await SpatialQuery.rows(
            f"""
            WITH center AS (SELECT ST_SetSRID(ST_MakePoint($3, $4), {COORDINATE_SYSTEM})::geography AS point)
            SELECT code, title, category, url, started_at, closed_at,
                   ST_Y(location) AS latitude, ST_X(location) AS longitude,
                   round((ST_Distance(location::geography, center.point) / 1000)::numeric, 1)::float
                       AS distance_kilometers
            FROM natural_events, center
            WHERE started_at >= $1 AND started_at < $2 AND ST_DWithin(location::geography, center.point, $5)
            ORDER BY started_at DESC
            """,
            start,
            end,
            point.x,
            point.y,
            kilometers * 1000.0,
        )
        return msgspec.convert(rows, list[FoundEvent])
