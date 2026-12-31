from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations

PLACES = """
    CREATE VIEW published.{name} AS
    SELECT code, name, altitude_meters, area::geometry(MultiPolygon, 4326) AS area
    FROM public.places WHERE level = '{level}'
"""

# Of the bulletins about the same day, the nearest one holds.
HAZARDS = """
    CREATE VIEW published.hazards AS
    SELECT area.id, nearest.kind, nearest.valid_on, zone.level, zone.label, zone.description, zone.advice,
           zone.starts_at, zone.ends_at, area.area::geometry(Polygon, 4326) AS area
    FROM (
        SELECT DISTINCT ON (kind, valid_on) id, kind, valid_on
        FROM public.hazard_bulletins WHERE valid_on >= (now() AT TIME ZONE 'America/Lima')::date
        ORDER BY kind, valid_on, forecast_day, collected_at DESC
    ) AS nearest
    JOIN public.hazard_zones AS zone ON zone.bulletin_id = nearest.id
    JOIN public.hazard_areas AS area ON area.zone_id = zone.id
"""

HAZARD = """
    CREATE VIEW published.{name} AS
    SELECT id, valid_on, level, label, description, advice, starts_at, ends_at, area
    FROM published.hazards WHERE kind = '{kind}'
"""

# The same rule as AgencyInCharge: the USGS while the IGP has failed three times in a row.
EARTHQUAKES = """
    CREATE VIEW published.earthquakes AS
    SELECT id, agency, code, occurred_at, magnitude, depth_kilometers, reference, intensity,
           location::geometry(Point, 4326) AS location
    FROM public.earthquakes
    WHERE agency = (
        SELECT CASE WHEN count(*) >= 3 THEN 'USGS' ELSE 'IGP' END
        FROM public.collection_runs
        WHERE source = 'igp_earthquakes' AND NOT succeeded AND finished_at > coalesce(
            (SELECT max(finished_at) FROM public.collection_runs WHERE source = 'igp_earthquakes' AND succeeded),
            '-infinity'))
"""

AIRPORTS = """
    CREATE VIEW published.airports AS
    SELECT DISTINCT ON (airport) airport, airport_name, observed_at, altitude_meters, temperature_celsius,
           wind_knots, wind_direction_degrees, report, location::geometry(Point, 4326) AS location
    FROM public.airport_observations ORDER BY airport, observed_at DESC
"""

STATIONS = """
    CREATE VIEW published.stations AS
    SELECT code, name, category, altitude_meters, department, province, district,
           location::geometry(Point, 4326) AS location
    FROM public.weather_stations
"""

# GeoServer reads here which column tells the rows of a view apart. It names the columns.
KEYS = """
    CREATE TABLE published.gt_pk_metadata (
        table_schema varchar(32) NOT NULL, table_name varchar(32) NOT NULL, pk_column varchar(32) NOT NULL,
        pk_column_idx integer, pk_policy varchar(32), pk_sequence varchar(64), UNIQUE (table_schema, table_name))
"""
KEY_OF_EACH_VIEW = """
    INSERT INTO published.gt_pk_metadata (table_schema, table_name, pk_column, pk_policy) VALUES
        ('published', 'departments', 'code', 'assigned'), ('published', 'provinces', 'code', 'assigned'),
        ('published', 'districts', 'code', 'assigned'), ('published', 'river_floods', 'id', 'assigned'),
        ('published', 'gullies', 'id', 'assigned'), ('published', 'wildfires', 'id', 'assigned'),
        ('published', 'weather_warnings', 'id', 'assigned'), ('published', 'earthquakes', 'id', 'assigned'),
        ('published', 'airports', 'airport', 'assigned'), ('published', 'stations', 'code', 'assigned')
"""

HAZARD_TILES = """
    CREATE FUNCTION published.hazard_tiles(z integer, x integer, y integer, query json) RETURNS bytea
    LANGUAGE sql STABLE PARALLEL SAFE AS $$
        SELECT ST_AsMVT(feature, 'hazards', 4096, 'shape') FROM (
            SELECT level, label, description, advice, valid_on::text AS valid_on,
                   starts_at::text AS starts_at, ends_at::text AS ends_at,
                   ST_AsMVTGeom(ST_Transform(area, 3857), ST_TileEnvelope(z, x, y), 4096, 64) AS shape
            FROM published.hazards
            WHERE kind = query->>'kind'
              AND valid_on::text = coalesce(query->>'day', (now() AT TIME ZONE 'America/Lima')::date::text)
              AND area && ST_Transform(ST_TileEnvelope(z, x, y), 4326)
            ORDER BY level
        ) AS feature WHERE shape IS NOT NULL
    $$
"""


class Migration(TortoiseMigration):
    """The only schema that Martin and GeoServer see, through a user that cannot write."""

    dependencies = [("models", "0003_cells")]

    operations = [
        operations.RunSQL("CREATE SCHEMA published"),
        operations.RunSQL(PLACES.format(name="departments", level="department")),
        operations.RunSQL(PLACES.format(name="provinces", level="province")),
        operations.RunSQL(PLACES.format(name="districts", level="district")),
        operations.RunSQL(HAZARDS),
        operations.RunSQL(HAZARD.format(name="river_floods", kind="river_flood")),
        operations.RunSQL(HAZARD.format(name="gullies", kind="gully")),
        operations.RunSQL(HAZARD.format(name="wildfires", kind="wildfire")),
        operations.RunSQL(HAZARD.format(name="weather_warnings", kind="weather")),
        operations.RunSQL(EARTHQUAKES),
        operations.RunSQL(AIRPORTS),
        operations.RunSQL(STATIONS),
        operations.RunSQL(KEYS),
        operations.RunSQL(KEY_OF_EACH_VIEW),
        operations.RunSQL(HAZARD_TILES),
    ]
