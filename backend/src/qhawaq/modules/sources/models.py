from __future__ import annotations

from tortoise import fields
from tortoise.models import Model


class CollectionRunModel(Model):
    id = fields.BigIntField(primary_key=True)
    source = fields.CharField(max_length=64)
    started_at = fields.DatetimeField()
    finished_at = fields.DatetimeField()
    succeeded = fields.BooleanField()
    records = fields.IntField(default=0)
    data_time = fields.DatetimeField(null=True)
    error = fields.TextField(null=True)

    class Meta(Model.Meta):
        table = "collection_runs"
