from __future__ import annotations

import duckdb


class ArchiveQuery:
    @staticmethod
    def rows(query: str) -> list[tuple[object, ...]]:
        with duckdb.connect() as connection:
            return connection.execute(query).fetchall()
