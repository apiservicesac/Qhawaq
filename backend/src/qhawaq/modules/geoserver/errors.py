from __future__ import annotations

from dooservice_kernel.errors import UpstreamError


class GeoserverError(UpstreamError):
    code = "geoserver_error"
    title = "GeoServer Error"
