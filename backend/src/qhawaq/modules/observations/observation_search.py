from __future__ import annotations

from typing import Any

from qhawaq.shared.spatial_query import SpatialQuery


class ObservationSearch:
    async def airports(self) -> list[dict[str, Any]]:
        """The last measurement of each airport."""
        return await SpatialQuery.rows(
            """
            SELECT DISTINCT ON (airport) airport, airport_name, observed_at, altitude_meters, temperature_celsius,
                   wind_knots, wind_direction_degrees, report,
                   ST_Y(location) AS latitude, ST_X(location) AS longitude
            FROM airport_observations ORDER BY airport, observed_at DESC
            """
        )

    async def stations(self) -> list[dict[str, Any]]:
        return await SpatialQuery.rows(
            """
            SELECT code, name, category, altitude_meters, department, province, district,
                   ST_Y(location) AS latitude, ST_X(location) AS longitude
            FROM weather_stations ORDER BY code
            """
        )
