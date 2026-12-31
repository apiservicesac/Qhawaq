from __future__ import annotations

from dooservice_kernel.registry import Module

from .config import GeoserverConfig


class GeoserverModule(Module):
    name = "geoserver"
    config_sections = (GeoserverConfig,)
