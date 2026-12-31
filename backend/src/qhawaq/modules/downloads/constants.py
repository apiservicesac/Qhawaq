from __future__ import annotations

from .dataset import Dataset
from .file_format import FileFormat

LONGEST_GEOJSON_DAYS = 31
# Past these the server says it is busy instead of making everyone wait.
MOST_EXPORTS_AT_ONCE = 6

CELL_SHAPE = "hexagon"

DATASETS = {
    dataset.name: dataset
    for dataset in (
        Dataset(
            "cells",
            "Daily summary of every H3 cell",
            "NOAA GFS, SENAMHI, IGP",
            "cells/day={day}/*.parquet",
            CELL_SHAPE,
            366,
        ),
        Dataset(
            "earthquakes",
            "Earthquakes",
            "IGP, USGS",
            "earthquakes/day={day}/*.parquet",
            "location",
            366,
        ),
        Dataset(
            "airport_observations",
            "Airport measurements",
            "NOAA",
            "airport_observations/day={day}/*.parquet",
            "location",
            366,
        ),
        Dataset(
            "river_floods",
            "River flood areas",
            "SENAMHI",
            "hazards/kind=river_flood/day={day}/*.parquet",
            "area",
            31,
        ),
        Dataset("gullies", "Gully areas", "SENAMHI", "hazards/kind=gully/day={day}/*.parquet", "area", 31),
        Dataset("wildfires", "Wildfire areas", "SENAMHI", "hazards/kind=wildfire/day={day}/*.parquet", "area", 31),
        Dataset(
            "weather_warnings",
            "Weather warning areas",
            "SENAMHI",
            "hazards/kind=weather/day={day}/*.parquet",
            "area",
            31,
        ),
    )
}

MEDIA_TYPES = {
    FileFormat.CSV: "text/csv; charset=utf-8",
    FileFormat.GEOJSON: "application/geo+json",
    FileFormat.GEOPARQUET: "application/vnd.apache.parquet",
}
EXTENSIONS = {FileFormat.CSV: "csv", FileFormat.GEOJSON: "geojson", FileFormat.GEOPARQUET: "parquet"}
