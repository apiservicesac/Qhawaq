from tortoise import fields
from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations


class Migration(TortoiseMigration):
    dependencies = [("models", "0002_collection")]

    operations = [
        operations.CreateModel(
            name="TerritoryCellModel",
            fields=[
                ("cell", fields.CharField(max_length=16, primary_key=True)),
                ("altitude_meters", fields.FloatField()),
            ],
            options={"table": "territory_cells", "app": "models", "pk_attr": "cell"},
        ),
    ]
