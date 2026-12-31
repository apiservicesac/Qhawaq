from __future__ import annotations

from collections.abc import Iterable, Mapping

import msgspec
import numpy
from shapely import to_geojson, transform
from shapely.geometry.base import BaseGeometry
from starlette.responses import Response


class GeoJsonResponse(Response):
    """A GeoJSON answer. Six decimals are ten centimeters, more than any source measures."""

    media_type = "application/geo+json"

    @classmethod
    def of_features(cls, features: Iterable[tuple[BaseGeometry, Mapping[str, object]]]) -> GeoJsonResponse:
        return cls(
            msgspec.json.encode(
                {
                    "type": "FeatureCollection",
                    "features": [cls.feature(geometry, properties) for geometry, properties in features],
                }
            )
        )

    @classmethod
    def feature(cls, geometry: BaseGeometry, properties: Mapping[str, object]) -> dict[str, object]:
        rounded = to_geojson(transform(geometry, cls.rounded))
        return {"type": "Feature", "geometry": msgspec.Raw(rounded.encode()), "properties": properties}

    @staticmethod
    def rounded(coordinates: numpy.ndarray) -> numpy.ndarray:
        return coordinates.round(6)
