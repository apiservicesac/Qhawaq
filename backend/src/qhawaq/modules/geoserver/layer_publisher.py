from __future__ import annotations

from collections.abc import Sequence
from urllib.parse import unquote, urlsplit

from qhawaq.modules.layers.layer_shape import LayerShape
from qhawaq.modules.layers.published_layer import PublishedLayer

from .constants import LAYER_EXTENT, STORE, STYLE_CONTENT_TYPE, WORKSPACE
from .geoserver_service import GeoserverService
from .layer_style import LayerStyle


class LayerPublisher:
    """Leaves GeoServer with the published layers and nothing older. It starts over each time,
    so what GeoServer serves is always what the code says."""

    def __init__(self, geoserver: GeoserverService, database_url: str) -> None:
        self.geoserver = geoserver
        self.database = urlsplit(database_url)

    async def publish(self, layers: Sequence[PublishedLayer]) -> None:
        await self.geoserver.delete(f"workspaces/{WORKSPACE}?recurse=true")
        await self.geoserver.create("workspaces", {"workspace": {"name": WORKSPACE}})
        await self.geoserver.create(f"workspaces/{WORKSPACE}/datastores", {"dataStore": self.store()})
        for layer in layers:
            await self.publish_layer(layer)

    async def publish_layer(self, layer: PublishedLayer) -> None:
        await self.geoserver.create_from_text(
            f"workspaces/{WORKSPACE}/styles?name={layer.name}", LayerStyle(layer).render(), STYLE_CONTENT_TYPE
        )
        await self.geoserver.create(
            f"workspaces/{WORKSPACE}/datastores/{STORE}/featuretypes", {"featureType": self.feature_type(layer)}
        )
        style = {"name": f"{WORKSPACE}:{layer.name}", "workspace": WORKSPACE}
        await self.geoserver.change(f"layers/{WORKSPACE}:{layer.name}", {"layer": {"defaultStyle": style}})

    def store(self) -> dict[str, object]:
        parameters = {
            "dbtype": "postgis",
            "host": self.database.hostname,
            "port": self.database.port or 5432,
            "database": self.database.path.lstrip("/"),
            "schema": "published",
            "user": unquote(self.database.username or ""),
            "passwd": unquote(self.database.password or ""),
            "Expose primary keys": "true",
            "Primary key metadata table": "published.gt_pk_metadata",
        }
        entries = [{"@key": key, "$": str(value)} for key, value in parameters.items()]
        return {"name": STORE, "enabled": True, "connectionParameters": {"entry": entries}}

    def feature_type(self, layer: PublishedLayer) -> dict[str, object]:
        description: dict[str, object] = {
            "name": layer.name,
            "title": layer.title,
            "abstract": f"Source: {layer.agency}. This is information, not an official warning.",
            "srs": "EPSG:4326",
            "nativeBoundingBox": LAYER_EXTENT,
            "latLonBoundingBox": LAYER_EXTENT,
        }
        if layer.moment:
            description["metadata"] = {"entry": [{"@key": "time", "dimensionInfo": self.time_of(layer)}]}
        return description

    def time_of(self, layer: PublishedLayer) -> dict[str, object]:
        """Without asking for a date, areas are today's, the first day in force, and points
        those of the last year."""
        default = (
            {"strategy": "FIXED", "referenceValue": "P1Y/PRESENT"}
            if layer.shape is LayerShape.POINT
            else {"strategy": "MINIMUM"}
        )
        return {
            "enabled": True,
            "attribute": layer.moment,
            "presentation": "LIST" if layer.shape is LayerShape.AREA else "CONTINUOUS_INTERVAL",
            "units": "ISO8601",
            "defaultValue": default,
        }
