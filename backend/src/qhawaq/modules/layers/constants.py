from __future__ import annotations

from .layer_shape import LayerShape
from .legend_class import LegendClass
from .published_layer import PublishedLayer

# The colors SENAMHI draws its layers with, taken from the styles of its map server.
CACHE_SECONDS = 3600

RIVER_FLOOD_LEGEND = (
    LegendClass.of_level(1, "Nivel 1", "#ffff05", 0.7),
    LegendClass.of_level(2, "Nivel 2", "#feae31", 0.7),
    LegendClass.of_level(3, "Nivel 3", "#fb0505", 0.7),
)
WARNING_LEGEND = (
    LegendClass.of_level(1, "Nivel 1", "#ffffff", 0.4),
    LegendClass.of_level(2, "Nivel 2", "#ffff05", 0.7),
    LegendClass.of_level(3, "Nivel 3", "#feae31", 0.7),
    LegendClass.of_level(4, "Nivel 4", "#fb0505", 0.7),
)
WILDFIRE_LEGEND = (
    LegendClass.of_level(1, "Bajo", "#ffffff", 0),
    LegendClass.of_level(2, "Moderado", "#66e386", 1),
    LegendClass.of_level(3, "Alto", "#fdfe38", 1),
    LegendClass.of_level(4, "Muy alto", "#feae31", 1),
    LegendClass.of_level(5, "Extremo", "#fc1331", 1),
)
# The IGP colors an earthquake by its depth.
EARTHQUAKE_LEGEND = (
    LegendClass("Superficial", "#fe0000", below=61),
    LegendClass("Intermedio", "#0bb900", minimum=61, below=301),
    LegendClass("Profundo", "#0059fe", minimum=301),
)

BOUNDARY_TILES = "boundaries"
HAZARD_TILES = "hazards?kind={kind}"

LAYERS = (
    PublishedLayer(
        name="departments",
        title="Departments",
        agency="IGN",
        shape=LayerShape.BOUNDARY,
        legend=(LegendClass("Departamento", "#3c3c3c"),),
        tiles=BOUNDARY_TILES,
        tile_layer="departments",
    ),
    PublishedLayer(
        name="provinces",
        title="Provinces",
        agency="IGN",
        shape=LayerShape.BOUNDARY,
        legend=(LegendClass("Provincia", "#6e6e6e"),),
        tiles=BOUNDARY_TILES,
        tile_layer="provinces",
    ),
    PublishedLayer(
        name="districts",
        title="Districts",
        agency="IGN",
        shape=LayerShape.BOUNDARY,
        legend=(LegendClass("Distrito", "#a0a0a0"),),
        tiles=BOUNDARY_TILES,
        tile_layer="districts",
    ),
    PublishedLayer(
        name="river_floods",
        title="River floods",
        agency="SENAMHI",
        shape=LayerShape.AREA,
        legend=RIVER_FLOOD_LEGEND,
        tiles=HAZARD_TILES.format(kind="river_flood"),
        tile_layer="hazards",
        column="level",
        moment="valid_on",
    ),
    PublishedLayer(
        name="gullies",
        title="Gully activation",
        agency="SENAMHI",
        shape=LayerShape.AREA,
        legend=WARNING_LEGEND,
        tiles=HAZARD_TILES.format(kind="gully"),
        tile_layer="hazards",
        column="level",
        moment="valid_on",
    ),
    PublishedLayer(
        name="wildfires",
        title="Wildfire weather index",
        agency="SENAMHI",
        shape=LayerShape.AREA,
        legend=WILDFIRE_LEGEND,
        tiles=HAZARD_TILES.format(kind="wildfire"),
        tile_layer="hazards",
        column="level",
        moment="valid_on",
    ),
    PublishedLayer(
        name="weather_warnings",
        title="Weather warnings",
        agency="SENAMHI",
        shape=LayerShape.AREA,
        legend=WARNING_LEGEND,
        tiles=HAZARD_TILES.format(kind="weather"),
        tile_layer="hazards",
        column="level",
        moment="valid_on",
    ),
    PublishedLayer(
        name="earthquakes",
        title="Earthquakes of the last year",
        agency="IGP, or USGS while it does not answer",
        shape=LayerShape.POINT,
        legend=EARTHQUAKE_LEGEND,
        tiles="earthquakes",
        tile_layer="earthquakes",
        column="depth_kilometers",
        moment="occurred_at",
    ),
    PublishedLayer(
        name="airports",
        title="Last measurement of each airport",
        agency="NOAA",
        shape=LayerShape.POINT,
        legend=(LegendClass("Aeropuerto", "#5b3fa0"),),
        tiles="airports",
        tile_layer="airports",
    ),
    PublishedLayer(
        name="stations",
        title="Weather stations",
        agency="SENAMHI",
        shape=LayerShape.POINT,
        legend=(LegendClass("Estación", "#1f7a8c"),),
        tiles="stations",
        tile_layer="stations",
    ),
)

READER_STATEMENTS = (
    """
    DO $$ BEGIN
        IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'qhawaq_reader') THEN
            CREATE ROLE qhawaq_reader;
        END IF;
    END $$
    """,
    "ALTER ROLE qhawaq_reader WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE",
    "ALTER ROLE qhawaq_reader SET default_transaction_read_only = on",
    "ALTER ROLE qhawaq_reader SET statement_timeout = '30s'",
    "GRANT USAGE ON SCHEMA published TO qhawaq_reader",
    "GRANT SELECT ON ALL TABLES IN SCHEMA published TO qhawaq_reader",
)
