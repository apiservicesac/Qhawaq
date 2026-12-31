from __future__ import annotations

from typing import Any

from tortoise import Tortoise


class SpatialQuery:
    """Runs the SQL of PostGIS, which the models cannot express. Values go in as parameters."""

    @staticmethod
    async def rows(statement: str, *values: object) -> list[dict[str, Any]]:
        return await Tortoise.get_connection("default").execute_query_dict(statement, list(values))
