from __future__ import annotations

from collections.abc import Sequence

from .downloader import Downloader


class SenamhiMapService:
    """SENAMHI's public WFS."""

    SERVER = "senamhi"
    AGENCY = "SENAMHI"
    ADDRESS = "https://idesep.senamhi.gob.pe/geoserver/ows"

    def __init__(self, downloader: Downloader) -> None:
        self.downloader = downloader

    async def read(self, layer: str, only: Sequence[str] = ()) -> bytes:
        parameters = {
            "service": "WFS",
            "version": "2.0.0",
            "request": "GetFeature",
            "outputFormat": "application/json",
            "typeNames": layer,
        }
        if only:
            parameters["propertyName"] = ",".join(only)
        return await self.downloader.read(self.ADDRESS, parameters)
