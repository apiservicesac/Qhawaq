from __future__ import annotations

from datetime import datetime

import msgspec
from shapely import Point, to_wkb
from shapely.geometry.base import BaseGeometry

from qhawaq.shared.constants import COORDINATE_SYSTEM
from qhawaq.shared.spatial_query import SpatialQuery

from .agency_in_charge import AgencyInCharge
from .found_earthquake import FoundEarthquake


class EarthquakeSearch:
    """Reads the earthquakes of the agency in charge, the newest first."""

    def __init__(self, agency: AgencyInCharge) -> None:
        self.agency = agency

    async def inside(
        self, zone: BaseGeometry | None, start: datetime, end: datetime, minimum_magnitude: float, limit: int
    ) -> list[FoundEarthquake]:
        rows = await SpatialQuery.rows(
            f"""
            SELECT agency, code, occurred_at, ST_Y(location) AS latitude, ST_X(location) AS longitude,
                   depth_kilometers, magnitude, reference, intensity
            FROM earthquakes
            WHERE agency = $1 AND occurred_at >= $2 AND occurred_at < $3 AND coalesce(magnitude, 0) >= $4
              AND ($5::bytea IS NULL OR ST_Intersects(location, ST_GeomFromWKB($5, {COORDINATE_SYSTEM})))
            ORDER BY occurred_at DESC LIMIT $6
            """,
            (await self.agency.current()).value,
            start,
            end,
            minimum_magnitude,
            None if zone is None else to_wkb(zone),
            limit,
        )
        return msgspec.convert(rows, list[FoundEarthquake])

    async def around(self, point: Point, kilometers: int, since: datetime) -> list[FoundEarthquake]:
        rows = await SpatialQuery.rows(
            f"""
            WITH center AS (SELECT ST_SetSRID(ST_MakePoint($3, $4), {COORDINATE_SYSTEM})::geography AS point)
            SELECT agency, code, occurred_at, ST_Y(location) AS latitude, ST_X(location) AS longitude,
                   depth_kilometers, magnitude, reference, intensity,
                   round((ST_Distance(location::geography, center.point) / 1000)::numeric, 1)::float
                       AS distance_kilometers
            FROM earthquakes, center
            WHERE agency = $1 AND occurred_at >= $2 AND ST_DWithin(location::geography, center.point, $5)
            ORDER BY occurred_at DESC
            """,
            (await self.agency.current()).value,
            since,
            point.x,
            point.y,
            kilometers * 1000.0,
        )
        return msgspec.convert(rows, list[FoundEarthquake])
