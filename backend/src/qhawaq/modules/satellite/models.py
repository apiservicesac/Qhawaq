from __future__ import annotations

from tortoise import fields
from tortoise.models import Model

from qhawaq.shared.geometry_field import GeometryField


class NaturalEventModel(Model):
    code = fields.CharField(max_length=32, primary_key=True)
    title = fields.TextField()
    category = fields.CharField(max_length=32)
    url = fields.TextField()
    started_at = fields.DatetimeField(db_index=True)
    closed_at = fields.DatetimeField(null=True)
    location = GeometryField("Point")

    class Meta(Model.Meta):
        table = "natural_events"
