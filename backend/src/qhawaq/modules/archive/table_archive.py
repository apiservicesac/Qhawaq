from __future__ import annotations

import asyncio
from functools import partial

import msgspec
import pyarrow
from pyarrow import parquet

from .archive_storage import ArchiveStorage
from .constants import GEOPARQUET_VERSION


class TableArchive:
    """Tables kept as Parquet, or as GeoParquet when one of their columns is a geometry."""

    def __init__(self, storage: ArchiveStorage) -> None:
        self.storage = storage

    def holds(self, name: str) -> bool:
        return self.storage.holds(name)

    def names(self, pattern: str) -> list[str]:
        return self.storage.names(pattern)

    async def save(self, name: str, table: pyarrow.Table, geometry: str = "") -> None:
        described = self.describe_geometry(table, geometry) if geometry else table
        write = partial(parquet.write_table, described, compression="zstd")
        await asyncio.to_thread(self.storage.save, name, write)

    async def read(self, name: str) -> pyarrow.Table:
        return await asyncio.to_thread(parquet.ParquetFile(self.storage.path(name)).read)

    def count(self, name: str) -> int:
        return parquet.read_metadata(self.storage.path(name)).num_rows

    @staticmethod
    def describe_geometry(table: pyarrow.Table, geometry: str) -> pyarrow.Table:
        """Without a stated system, GeoParquet means longitude and latitude, which is ours."""
        description = {
            "version": GEOPARQUET_VERSION,
            "primary_column": geometry,
            "columns": {geometry: {"encoding": "WKB", "geometry_types": []}},
        }
        return table.replace_schema_metadata({"geo": msgspec.json.encode(description)})
