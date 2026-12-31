from __future__ import annotations

from datetime import timedelta

SECONDS_BETWEEN_ARCHIVINGS = 3600

# Agencies revise recent figures, so the files of these days are written again.
REVISED_DAYS = timedelta(days=10)

# The GeoParquet version whose metadata the files carry.
GEOPARQUET_VERSION = "1.1.0"
