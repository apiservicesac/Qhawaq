from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations

HAZARD_TILES = """
    CREATE OR REPLACE FUNCTION published.hazard_tiles(z integer, x integer, y integer, query json) RETURNS bytea
    LANGUAGE sql STABLE PARALLEL SAFE SET plan_cache_mode = force_custom_plan AS $$
        WITH areas_of_the_day AS MATERIALIZED (
            SELECT level, label, description, advice, valid_on, starts_at, ends_at, area
            FROM published.hazards
            WHERE kind = query->>'kind'
              AND valid_on::text = coalesce(query->>'day', (now() AT TIME ZONE 'America/Lima')::date::text)
              AND area && ST_Transform(ST_TileEnvelope(z, x, y), 4326)
        )
        SELECT ST_AsMVT(feature, 'hazards', 4096, 'shape') FROM (
            SELECT level, label, description, advice, valid_on::text AS valid_on,
                   starts_at::text AS starts_at, ends_at::text AS ends_at,
                   ST_AsMVTGeom(ST_Transform(area, 3857), ST_TileEnvelope(z, x, y), 4096, 64) AS shape
            FROM areas_of_the_day
            ORDER BY level
        ) AS feature WHERE shape IS NOT NULL
    $$
"""


class Migration(TortoiseMigration):
    """Only the areas of the day are drawn. A plan shared by every day drew the ones of the whole
    year before choosing, which took longer than a tile may take."""

    dependencies = [("models", "0007_natural_events")]

    operations = [operations.RunSQL(HAZARD_TILES)]
