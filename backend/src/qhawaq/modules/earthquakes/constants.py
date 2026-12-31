from __future__ import annotations

from datetime import timedelta

IGP_ADDRESS = "https://ide.igp.gob.pe/arcgis/rest/services/monitoreocensis/SismosReportados/MapServer/0/query"
USGS_ADDRESS = "https://earthquake.usgs.gov/fdsnws/event/1/query"

IGP_FAILURES_BEFORE_USGS = 3
REVISED_FOR = timedelta(days=7)

# Our names for each agency's columns.
IGP_COLUMNS = {
    "code": "code",
    "occurred_milliseconds": "fechaevento",
    "latitude": "lat",
    "longitude": "lon",
    "depth": "prof",
    "magnitude": "magnitud",
    "reference": "ref",
    "intensity": "int_",
}
USGS_COLUMNS = {"code": "id", "occurred_milliseconds": "time", "magnitude": "mag"}
LONGEST_SEARCH_DAYS = 366
