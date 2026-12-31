from __future__ import annotations

from enum import StrEnum


class FileFormat(StrEnum):
    CSV = "csv"
    GEOJSON = "geojson"
    GEOPARQUET = "geoparquet"
