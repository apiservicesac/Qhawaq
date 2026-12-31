from __future__ import annotations

from io import BytesIO
from zipfile import BadZipFile, ZipFile

import h3
from shapely import MultiPolygon
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.feature_collection import FeatureCollection
from qhawaq.modules.sources.geojson import GeoJson
from qhawaq.shared.polygon_parts import PolygonParts

from .constants import BOUNDARY_LEVEL_NUMBERS, CELL_RESOLUTION
from .place import Place
from .place_level import PlaceLevel


class BoundaryReader:
    """Reads the national geography institute's boundaries as OCHA packs them, one file per level."""

    def read(self, content: bytes) -> list[Place]:
        try:
            with ZipFile(BytesIO(content)) as archive:
                return [place for level in PlaceLevel for place in self.places(archive, level)]
        except (BadZipFile, KeyError) as error:
            raise SourceDataError(f"The boundaries are not packed as expected: {error}") from error

    def places(self, archive: ZipFile, level: PlaceLevel) -> list[Place]:
        collection = GeoJson.read(
            archive.read(f"per_admin{BOUNDARY_LEVEL_NUMBERS[level]}.geojson"), FeatureCollection[dict[str, object]]
        )
        return [self.place(level, feature.properties, feature.shape()) for feature in collection.features]

    def place(self, level: PlaceLevel, properties: dict[str, object], shape: BaseGeometry | None) -> Place:
        prefix = f"adm{BOUNDARY_LEVEL_NUMBERS[level]}"
        name = str(properties[f"{prefix}_name"])
        if shape is None:
            raise SourceDataError(f"{name} has no boundary")
        area = MultiPolygon(PolygonParts.of(shape))
        center = area.representative_point()
        return Place(
            code=str(properties[f"{prefix}_srcid"]).removeprefix("PE"),
            level=level,
            name=name,
            area=area,
            center=center,
            cell=h3.latlng_to_cell(center.y, center.x, CELL_RESOLUTION),
        )
