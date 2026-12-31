from __future__ import annotations

from typing import Any

from shapely import from_wkb, get_srid, set_srid, to_wkb
from shapely.geometry.base import BaseGeometry
from tortoise.fields import Field
from tortoise.models import Model

from qhawaq.shared.constants import COORDINATE_SYSTEM, UNDECLARED_COORDINATE_SYSTEM
from qhawaq.shared.coordinate_system_error import CoordinateSystemError


class GeometryField(Field[BaseGeometry]):
    """A PostGIS geometry in longitude and latitude, read and written as a Shapely one."""

    field_type = BaseGeometry

    def __init__(self, geometry_type: str = "Geometry", **options: Any) -> None:
        super().__init__(**options)
        self.geometry_type = geometry_type
        self.SQL_TYPE = f"geometry({geometry_type},{COORDINATE_SYSTEM})"

    def to_db_value(self, value: BaseGeometry | None, instance: type[Model] | Model) -> str | None:
        self.validate(value)
        if value is None:
            return None
        self.require_supported(value)
        return to_wkb(set_srid(value, COORDINATE_SYSTEM), hex=True, include_srid=True)

    def to_python_value(self, value: str | BaseGeometry | None) -> BaseGeometry | None:
        if value is None or isinstance(value, BaseGeometry):
            return value
        return from_wkb(value)

    def require_supported(self, geometry: BaseGeometry) -> None:
        declared = int(get_srid(geometry))
        if declared not in (UNDECLARED_COORDINATE_SYSTEM, COORDINATE_SYSTEM):
            raise CoordinateSystemError(f"EPSG:{declared} given, EPSG:{COORDINATE_SYSTEM} expected")
