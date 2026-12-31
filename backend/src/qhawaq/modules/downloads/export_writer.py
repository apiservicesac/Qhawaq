from __future__ import annotations

from datetime import date
from pathlib import Path

import h3
import msgspec
import numpy
import pyarrow
from pyarrow import csv, parquet
from shapely import (
    Polygon,
    from_wkb,
    get_x,
    get_y,
    intersects,
    point_on_surface,
    prepare,
    to_geojson,
    transform,
)

from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.shared.geojson_response import GeoJsonResponse

from .constants import CELL_SHAPE
from .export_order import ExportOrder
from .file_format import FileFormat


class ExportWriter:
    """Joins the days of a dataset that touch the zone into one file. Runs in its own process."""

    def __init__(self, order: ExportOrder) -> None:
        self.order = order
        self.geometry = order.dataset.geometry
        self.zone = None if order.zone is None else from_wkb(order.zone)
        self.hexagons: dict[str, bytes] = {}

    @classmethod
    def write(cls, order: ExportOrder) -> int:
        """How many rows the file has. Without any, there is no file."""
        writer = cls(order)
        table = pyarrow.concat_tables([writer.read(day, path) for day, path in order.files], promote_options="default")
        if table.num_rows:
            writer.save(table)
        return table.num_rows

    def read(self, day: date, path: Path) -> pyarrow.Table:
        table = parquet.ParquetFile(path).read().replace_schema_metadata()
        if self.geometry == CELL_SHAPE:
            table = table.append_column(CELL_SHAPE, pyarrow.array(self.shapes_of(table["cell"]), pyarrow.binary()))
        if self.zone is not None and table.num_rows:
            prepare(self.zone)
            shapes = from_wkb(table[self.geometry].to_numpy(zero_copy_only=False))
            table = table.filter(pyarrow.array(intersects(self.zone, shapes)))
        days = pyarrow.array([day] * table.num_rows, pyarrow.date32())
        sources = pyarrow.array([self.order.dataset.source] * table.num_rows, pyarrow.string())
        return table.add_column(0, "day", days).append_column("source", sources)

    def shapes_of(self, cells: pyarrow.ChunkedArray) -> list[bytes]:
        names = cells.to_pylist()
        for cell in names:
            if cell not in self.hexagons:
                boundary = numpy.array(h3.cell_to_boundary(cell))[:, ::-1]
                self.hexagons[cell] = Polygon(boundary).wkb
        return [self.hexagons[cell] for cell in names]

    def save(self, table: pyarrow.Table) -> None:
        match self.order.file_format:
            case FileFormat.CSV:
                self.save_csv(table)
            case FileFormat.GEOJSON:
                self.save_geojson(table)
            case FileFormat.GEOPARQUET:
                described = TableArchive.describe_geometry(table, self.geometry)
                parquet.write_table(described, self.order.destination, compression="zstd")

    def save_csv(self, table: pyarrow.Table) -> None:
        """A spreadsheet has no use for a shape: a point of each one goes in its place."""
        points = point_on_surface(from_wkb(table[self.geometry].to_numpy(zero_copy_only=False)))
        located = (
            table.drop_columns(self.geometry)
            .append_column("latitude", pyarrow.array(get_y(points).round(6)))
            .append_column("longitude", pyarrow.array(get_x(points).round(6)))
        )
        csv.write_csv(located, self.order.destination)

    def save_geojson(self, table: pyarrow.Table) -> None:
        with self.order.destination.open("wb") as file:
            file.write(b'{"type":"FeatureCollection","features":[')
            for position, row in enumerate(table.to_pylist()):
                shape = transform(from_wkb(row.pop(self.geometry)), GeoJsonResponse.rounded)
                geometry = msgspec.Raw(to_geojson(shape).encode())
                file.write(b",\n" if position else b"\n")
                file.write(msgspec.json.encode({"type": "Feature", "geometry": geometry, "properties": row}))
            file.write(b"\n]}\n")
