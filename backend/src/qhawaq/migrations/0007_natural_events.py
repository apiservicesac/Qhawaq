from tortoise import fields
from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations

from qhawaq.shared.geometry_field import GeometryField


class Migration(TortoiseMigration):
    dependencies = [("models", "0006_past_hazards")]

    operations = [
        operations.CreateModel(
            name="NaturalEventModel",
            fields=[
                ("code", fields.CharField(max_length=32, primary_key=True)),
                ("title", fields.TextField()),
                ("category", fields.CharField(max_length=32)),
                ("url", fields.TextField()),
                ("started_at", fields.DatetimeField(db_index=True)),
                ("closed_at", fields.DatetimeField(null=True)),
                ("location", GeometryField("Point")),
            ],
            options={"table": "natural_events", "app": "models", "pk_attr": "code"},
        ),
    ]
