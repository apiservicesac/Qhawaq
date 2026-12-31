from __future__ import annotations

from datetime import UTC, datetime

from tortoise import fields
from tortoise.models import Model

from qhawaq.shared.geometry_field import GeometryField

from .constants import FULL_DOWNLOAD_EVERY
from .hazard_kind import HazardKind


class HazardBulletinModel(Model):
    id = fields.UUIDField(primary_key=True)
    kind = fields.CharEnumField(HazardKind, max_length=16)
    forecast_day = fields.SmallIntField()
    valid_on = fields.DateField()
    signature = fields.CharField(max_length=64)
    collected_at = fields.DatetimeField()
    measured_at = fields.DatetimeField(null=True)
    zones: fields.ReverseRelation[HazardZoneModel]

    class Meta(Model.Meta):
        table = "hazard_bulletins"
        unique_together = (("kind", "forecast_day", "valid_on"),)

    def still_holds(self, signature: str) -> bool:
        return self.signature == signature and datetime.now(UTC) - self.collected_at < FULL_DOWNLOAD_EVERY


class HazardZoneModel(Model):
    id = fields.UUIDField(primary_key=True)
    bulletin: fields.ForeignKeyRelation[HazardBulletinModel] = fields.ForeignKeyField(
        "models.HazardBulletinModel", related_name="zones"
    )
    label = fields.CharField(max_length=80)
    level = fields.SmallIntField(null=True)
    description = fields.TextField()
    advice = fields.TextField()
    starts_at = fields.DatetimeField(null=True)
    ends_at = fields.DatetimeField(null=True)
    areas: fields.ReverseRelation[HazardAreaModel]

    class Meta(Model.Meta):
        table = "hazard_zones"


class HazardAreaModel(Model):
    id = fields.BigIntField(primary_key=True)
    zone: fields.ForeignKeyRelation[HazardZoneModel] = fields.ForeignKeyField(
        "models.HazardZoneModel", related_name="areas"
    )
    area = GeometryField("Polygon")

    class Meta(Model.Meta):
        table = "hazard_areas"


class HazardCoverageModel(Model):
    """How much of a district each level of a bulletin covers."""

    id = fields.BigIntField(primary_key=True)
    bulletin: fields.ForeignKeyRelation[HazardBulletinModel] = fields.ForeignKeyField(
        "models.HazardBulletinModel", related_name="coverage"
    )
    district = fields.CharField(max_length=6)
    level = fields.SmallIntField(null=True)
    square_kilometers = fields.FloatField()

    class Meta(Model.Meta):
        table = "hazard_coverage"
        unique_together = (("bulletin", "district", "level"),)
