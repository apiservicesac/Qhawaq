from __future__ import annotations

from tortoise import fields
from tortoise.models import Model

from qhawaq.shared.geometry_field import GeometryField

from .seismic_agency import SeismicAgency


class EarthquakeModel(Model):
    id = fields.BigIntField(primary_key=True)
    agency = fields.CharEnumField(SeismicAgency, max_length=8)
    code = fields.CharField(max_length=32)
    occurred_at = fields.DatetimeField(db_index=True)
    location = GeometryField("Point")
    depth_kilometers = fields.FloatField(null=True)
    magnitude = fields.FloatField(null=True)
    reference = fields.TextField()
    intensity = fields.TextField()

    class Meta(Model.Meta):
        table = "earthquakes"
        unique_together = (("agency", "code"),)
