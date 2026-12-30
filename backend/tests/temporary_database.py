from __future__ import annotations

import os
from types import TracebackType
from typing import Self
from uuid import uuid4

import asyncpg


class TemporaryDatabase:
    """An empty database, without PostGIS, that lasts one test."""

    SERVER = os.environ.get("QHAWAQ_TEST_SERVER", "postgres://qhawaq:qhawaq@127.0.0.1:55440")

    def __init__(self) -> None:
        self.name = f"qhawaq_test_{uuid4().hex}"
        self.url = f"{self.SERVER}/{self.name}"

    async def __aenter__(self) -> Self:
        await self.administer(f'CREATE DATABASE "{self.name}"')
        return self

    async def __aexit__(
        self,
        error_type: type[BaseException] | None,
        error: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.administer(f'DROP DATABASE "{self.name}" WITH (FORCE)')

    async def administer(self, statement: str) -> None:
        connection = await asyncpg.connect(f"{self.SERVER}/postgres")
        try:
            await connection.execute(statement)
        finally:
            await connection.close()

    async def fetch_value(self, query: str) -> object:
        connection = await asyncpg.connect(self.url)
        try:
            return await connection.fetchval(query)
        finally:
            await connection.close()
