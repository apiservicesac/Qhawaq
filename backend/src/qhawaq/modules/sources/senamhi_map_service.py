from __future__ import annotations

from collections.abc import Sequence

from .constants import SENAMHI_ADDRESS
from .downloader import Downloader


class SenamhiMapService:
    """SENAMHI's public WFS."""

    def __init__(self, downloader: Downloader) -> None:
        self.downloader = downloader

    async def read(self, layer: str, only: Sequence[str] = (), view: str = "") -> bytes:
        """Some layers are views that take a parameter, such as which warning to show."""
        parameters = {
            "service": "WFS",
            "version": "2.0.0",
            "request": "GetFeature",
            "outputFormat": "application/json",
            "typeNames": layer,
        }
        if only:
            parameters["propertyName"] = ",".join(only)
        if view:
            parameters["viewparams"] = view
        return await self.downloader.read(SENAMHI_ADDRESS, parameters)
