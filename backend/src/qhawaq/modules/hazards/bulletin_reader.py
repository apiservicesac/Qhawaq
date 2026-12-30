from __future__ import annotations

from datetime import date, datetime
from hashlib import sha256
from typing import ClassVar

import msgspec
from shapely import Polygon, box
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.feature_collection import FeatureCollection
from qhawaq.modules.sources.geojson import GeoJson
from qhawaq.shared.peru_time import PeruTime
from qhawaq.shared.polygon_parts import PolygonParts

from .hazard_bulletin import HazardBulletin
from .hazard_layer import HazardLayer
from .hazard_level import HazardLevel
from .hazard_zone import HazardZone


class BulletinReader:
    """Reads a SENAMHI layer. Every zone it receives is in the bulletin, whatever its level."""

    ALLOWED_EXTENT: ClassVar[Polygon] = box(-86, -22, -64, 4)

    def __init__(self, layer: HazardLayer) -> None:
        self.layer = layer

    def signature(self, content: bytes) -> str:
        rows = sorted(msgspec.json.encode(columns, order="sorted") for columns in self.columns(content))
        return sha256(b"\n".join(rows)).hexdigest()

    def columns(self, content: bytes) -> list[dict[str, object]]:
        wanted = self.layer.signature_columns()
        features = GeoJson.read(content, FeatureCollection[dict[str, object]]).features
        return [{name: feature.properties.get(name) for name in wanted} for feature in features]

    def read(self, content: bytes) -> HazardBulletin:
        features = GeoJson.read(content, FeatureCollection[dict[str, object]]).features
        days = [self.day(feature.properties) for feature in features]
        return HazardBulletin(
            kind=self.layer.kind,
            forecast_day=self.layer.forecast_day,
            valid_on=max(days, default=PeruTime.today()),
            signature=self.signature(content),
            zones=[self.zone(feature.properties, feature.shape()) for feature in features],
        )

    def zone(self, properties: dict[str, object], shape: BaseGeometry | None) -> HazardZone:
        label = self.text(properties, self.layer.level)
        return HazardZone(
            label=label,
            level=HazardLevel.number_of(label),
            description=self.text(properties, self.layer.description),
            advice=self.text(properties, self.layer.advice),
            starts_at=self.moment(properties, self.layer.starts),
            ends_at=self.moment(properties, self.layer.ends),
            areas=[] if shape is None else self.polygons(shape),
        )

    def polygons(self, shape: BaseGeometry) -> list[Polygon]:
        if not self.ALLOWED_EXTENT.covers(box(*shape.bounds)):
            raise SourceDataError(f"{self.layer.layer}: a zone lies outside Peru, at {shape.bounds}")
        return PolygonParts.of(shape)

    def day(self, properties: dict[str, object]) -> date:
        text = self.text(properties, self.layer.published)
        try:
            return date.fromisoformat(text.removesuffix("Z"))
        except ValueError as error:
            raise SourceDataError(f"{self.layer.layer}: '{text}' is not a day") from error

    def moment(self, properties: dict[str, object], column: str) -> datetime | None:
        text = self.text(properties, column)
        if not text:
            return None
        try:
            return PeruTime.read(text)
        except ValueError as error:
            raise SourceDataError(f"{self.layer.layer}: '{text}' is not a moment") from error

    def text(self, properties: dict[str, object], column: str) -> str:
        value = properties.get(column)
        return "" if value is None else str(value).strip()
