from __future__ import annotations

SECONDS_BETWEEN_REVIEWS = 60
SIMULTANEOUS_TILES = 8

BOUNDARIES_FILE = "tiles/boundaries.pmtiles"
RELIEF_FILE = "tiles/relief.pmtiles"

# West, south, east and north of the relief. It has all its detail only up to a band next to the border.
RELIEF_BOUNDS = (-99.0, -27.0, -53.0, 9.0)
SURROUNDINGS_ZOOM = 7
NEIGHBORS_BAND_DEGREES = 0.5

# The zoom each view of places is drawn from.
BOUNDARY_ZOOMS = {"departments": 0, "provinces": 5, "districts": 7}
