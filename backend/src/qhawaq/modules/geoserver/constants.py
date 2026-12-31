from __future__ import annotations

from datetime import timedelta

WORKSPACE = "qhawaq"
STORE = "published"
REQUEST_TIMEOUT = timedelta(minutes=1)

STYLE_CONTENT_TYPE = "application/vnd.ogc.sld+xml"
STYLE_NAMESPACES = {
    "xmlns": "http://www.opengis.net/sld",
    "xmlns:ogc": "http://www.opengis.net/ogc",
    "version": "1.0.0",
}
BOUNDARY_WIDTH = "0.8"
POINT_SIZE = "8"
POINT_OUTLINE = "#1e1e1e"

# Written down because GeoServer cannot work it out of a layer that is empty when it is created.
LAYER_EXTENT = {"minx": -86, "miny": -22, "maxx": -64, "maxy": 4, "crs": "EPSG:4326"}
