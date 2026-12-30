from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations


class Migration(TortoiseMigration):
    initial = True

    operations = [
        operations.RunSQL("CREATE EXTENSION IF NOT EXISTS postgis"),
    ]
