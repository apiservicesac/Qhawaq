from __future__ import annotations

from tortoise import fields
from tortoise.models import Model

from qhawaq.shared.geometry_field import GeometryField

from .place_level import PlaceLevel


class PlaceModel(Model):
    code = fields.CharField(max_length=6, primary_key=True)
    level = fields.CharEnumField(PlaceLevel, max_length=16)
    name = fields.TextField()
    area = GeometryField("MultiPolygon")
    center = GeometryField("Point")
    cell = fields.CharField(max_length=16)
    altitude_meters = fields.FloatField()
    square_kilometers = fields.FloatField(null=True)

    class Meta(Model.Meta):
        table = "places"


class TerritoryCellModel(Model):
    cell = fields.CharField(max_length=16, primary_key=True)
    altitude_meters = fields.FloatField()

    class Meta(Model.Meta):
        table = "territory_cells"
