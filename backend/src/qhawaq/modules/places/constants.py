from __future__ import annotations

from .place_level import PlaceLevel

CACHE_SECONDS = 3600

BOUNDARY_DATASET_ADDRESS = "https://data.humdata.org/api/3/action/package_show"
BOUNDARY_DATASET = "cod-ab-per"
BOUNDARY_FILE = "per_admin_boundaries.geojson.zip"
# How OCHA numbers the levels in the names of its files and columns.
BOUNDARY_LEVEL_NUMBERS = {PlaceLevel.DEPARTMENT: 1, PlaceLevel.PROVINCE: 2, PlaceLevel.DISTRICT: 3}
FEWEST_PLACES = {PlaceLevel.DEPARTMENT: 25, PlaceLevel.PROVINCE: 196, PlaceLevel.DISTRICT: 1873}

CELL_RESOLUTION = 5
# Cells of about 5 square kilometers, whose altitudes are averaged into the larger ones.
SAMPLE_RESOLUTION = 7

TERRAIN_ADDRESS = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium"
# At this zoom a pixel covers about 150 meters.
TERRAIN_ZOOM = 10
SIMULTANEOUS_TILES = 8

PLACE_COLUMNS = """
    code, level, name, altitude_meters, round(square_kilometers::numeric, 1)::float AS square_kilometers, cell,
    round(ST_Y(center)::numeric, 6)::float AS latitude, round(ST_X(center)::numeric, 6)::float AS longitude
"""
