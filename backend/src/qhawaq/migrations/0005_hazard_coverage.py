from tortoise import fields
from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations


class Migration(TortoiseMigration):
    dependencies = [("models", "0004_published")]

    operations = [
        operations.AddField("PlaceModel", "square_kilometers", fields.FloatField(null=True)),
        operations.RunSQL("UPDATE places SET square_kilometers = ST_Area(area::geography) / 1000000"),
        operations.AddField("HazardBulletinModel", "measured_at", fields.DatetimeField(null=True)),
        operations.CreateModel(
            name="HazardCoverageModel",
            fields=[
                ("id", fields.BigIntField(primary_key=True, generated=True)),
                (
                    "bulletin",
                    fields.ForeignKeyField("models.HazardBulletinModel", related_name="coverage"),
                ),
                ("district", fields.CharField(max_length=6)),
                ("level", fields.SmallIntField(null=True)),
                ("square_kilometers", fields.FloatField()),
            ],
            options={
                "table": "hazard_coverage",
                "app": "models",
                "unique_together": (("bulletin", "district", "level"),),
                "pk_attr": "id",
            },
        ),
    ]
