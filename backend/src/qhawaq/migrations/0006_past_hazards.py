from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations

HAZARDS = """
    CREATE OR REPLACE VIEW published.hazards AS
    SELECT area.id, nearest.kind, nearest.valid_on, zone.level, zone.label, zone.description, zone.advice,
           zone.starts_at, zone.ends_at, area.area::geometry(Polygon, 4326) AS area
    FROM (
        SELECT DISTINCT ON (kind, valid_on) id, kind, valid_on
        FROM public.hazard_bulletins
        ORDER BY kind, valid_on, forecast_day, collected_at DESC
    ) AS nearest
    JOIN public.hazard_zones AS zone ON zone.bulletin_id = nearest.id
    JOIN public.hazard_areas AS area ON area.zone_id = zone.id
"""

# GeoServer shows the first day of a layer when nobody asks for one, so its layers start today.
HAZARD = """
    CREATE OR REPLACE VIEW published.{name} AS
    SELECT id, valid_on, level, label, description, advice, starts_at, ends_at, area
    FROM published.hazards WHERE kind = '{kind}' AND valid_on >= (now() AT TIME ZONE 'America/Lima')::date
"""


class Migration(TortoiseMigration):
    """The tiles of the hazards go back to every day the database keeps."""

    dependencies = [("models", "0005_hazard_coverage")]

    operations = [
        operations.RunSQL(HAZARD.format(name="river_floods", kind="river_flood")),
        operations.RunSQL(HAZARD.format(name="gullies", kind="gully")),
        operations.RunSQL(HAZARD.format(name="wildfires", kind="wildfire")),
        operations.RunSQL(HAZARD.format(name="weather_warnings", kind="weather")),
        operations.RunSQL(HAZARDS),
    ]
