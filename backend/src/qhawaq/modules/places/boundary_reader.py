from __future__ import annotations

from io import BytesIO
from typing import ClassVar
from zipfile import BadZipFile, ZipFile

import h3
from shapely import MultiPolygon
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.feature_collection import FeatureCollection
from qhawaq.modules.sources.geojson import GeoJson
from qhawaq.shared.polygon_parts import PolygonParts

from .place import Place
from .place_level import PlaceLevel


class BoundaryReader:
    """Reads the national geography institute's boundaries as OCHA packs them, one file per level."""

    CELL_RESOLUTION = 5
    COUNTRY_PREFIX = "PE"
    FILES: ClassVar[dict[PlaceLevel, str]] = {
        PlaceLevel.DEPARTMENT: "per_admin1.geojson",
        PlaceLevel.PROVINCE: "per_admin2.geojson",
        PlaceLevel.DISTRICT: "per_admin3.geojson",
    }
    COLUMNS: ClassVar[dict[PlaceLevel, str]] = {
        PlaceLevel.DEPARTMENT: "adm1",
        PlaceLevel.PROVINCE: "adm2",
        PlaceLevel.DISTRICT: "adm3",
    }

    def read(self, content: bytes) -> list[Place]:
        try:
            with ZipFile(BytesIO(content)) as archive:
                return [place for level in PlaceLevel for place in self.places(archive, level)]
        except (BadZipFile, KeyError) as error:
            raise SourceDataError(f"The boundaries are not packed as expected: {error}") from error

    def places(self, archive: ZipFile, level: PlaceLevel) -> list[Place]:
        collection = GeoJson.read(archive.read(self.FILES[level]), FeatureCollection[dict[str, object]])
        return [self.place(level, feature.properties, feature.shape()) for feature in collection.features]

    def place(self, level: PlaceLevel, properties: dict[str, object], shape: BaseGeometry | None) -> Place:
        prefix = self.COLUMNS[level]
        name = str(properties[f"{prefix}_name"])
        if shape is None:
            raise SourceDataError(f"{name} has no boundary")
        area = MultiPolygon(PolygonParts.of(shape))
        center = area.representative_point()
        return Place(
            code=str(properties[f"{prefix}_srcid"]).removeprefix(self.COUNTRY_PREFIX),
            level=level,
            name=name,
            area=area,
            center=center,
            cell=h3.latlng_to_cell(center.y, center.x, self.CELL_RESOLUTION),
        )
