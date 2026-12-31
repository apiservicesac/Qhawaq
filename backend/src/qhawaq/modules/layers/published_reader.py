from __future__ import annotations

from qhawaq.shared.spatial_query import SpatialQuery

from .constants import READER_STATEMENTS


class PublishedReader:
    """The user of Martin and GeoServer, which reads the published schema and nothing else."""

    async def prepare(self, password: str) -> None:
        for statement in READER_STATEMENTS:
            await SpatialQuery.rows(statement)
        [change] = await SpatialQuery.rows(
            "SELECT format('ALTER ROLE qhawaq_reader PASSWORD %L', $1::text) AS statement", password
        )
        await SpatialQuery.rows(change["statement"])
