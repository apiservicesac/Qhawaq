from __future__ import annotations

from tortoise import fields
from tortoise.models import Model

from qhawaq.shared.geometry_field import GeometryField


class ObservedPlace(Model):
    name = fields.CharField(max_length=40, primary_key=True)
    area = GeometryField("MultiPolygon", null=True)
    location = GeometryField("Point", null=True)

    class Meta(Model.Meta):
        table = "observed_places"
