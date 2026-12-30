from tortoise import fields
from tortoise.migrations import Migration as TortoiseMigration
from tortoise.migrations import operations

from qhawaq.modules.earthquakes.seismic_agency import SeismicAgency
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.shared.geometry_field import GeometryField


class Migration(TortoiseMigration):
    dependencies = [("models", "0001_postgis")]

    operations = [
        operations.CreateModel(
            name="CollectionRunModel",
            fields=[
                ("id", fields.BigIntField(primary_key=True)),
                ("source", fields.CharField(max_length=64)),
                ("started_at", fields.DatetimeField()),
                ("finished_at", fields.DatetimeField()),
                ("succeeded", fields.BooleanField()),
                ("records", fields.IntField(default=0)),
                ("data_time", fields.DatetimeField(null=True)),
                ("error", fields.TextField(null=True)),
            ],
            options={"table": "collection_runs", "app": "models", "pk_attr": "id"},
        ),
        operations.CreateModel(
            name="PlaceModel",
            fields=[
                ("code", fields.CharField(max_length=6, primary_key=True)),
                ("level", fields.CharEnumField(PlaceLevel, max_length=16)),
                ("name", fields.TextField()),
                ("area", GeometryField("MultiPolygon")),
                ("center", GeometryField("Point")),
                ("cell", fields.CharField(max_length=16)),
                ("altitude_meters", fields.FloatField()),
            ],
            options={"table": "places", "app": "models", "pk_attr": "code"},
        ),
        operations.CreateModel(
            name="HazardBulletinModel",
            fields=[
                ("id", fields.UUIDField(primary_key=True)),
                ("kind", fields.CharEnumField(HazardKind, max_length=16)),
                ("forecast_day", fields.SmallIntField()),
                ("valid_on", fields.DateField()),
                ("signature", fields.CharField(max_length=64)),
                ("collected_at", fields.DatetimeField()),
            ],
            options={
                "table": "hazard_bulletins",
                "app": "models",
                "pk_attr": "id",
                "unique_together": (("kind", "forecast_day", "valid_on"),),
            },
        ),
        operations.CreateModel(
            name="HazardZoneModel",
            fields=[
                ("id", fields.UUIDField(primary_key=True)),
                ("bulletin", fields.ForeignKeyField("models.HazardBulletinModel", related_name="zones")),
                ("label", fields.CharField(max_length=80)),
                ("level", fields.SmallIntField(null=True)),
                ("description", fields.TextField()),
                ("advice", fields.TextField()),
                ("starts_at", fields.DatetimeField(null=True)),
                ("ends_at", fields.DatetimeField(null=True)),
            ],
            options={"table": "hazard_zones", "app": "models", "pk_attr": "id"},
        ),
        operations.CreateModel(
            name="HazardAreaModel",
            fields=[
                ("id", fields.BigIntField(primary_key=True)),
                ("zone", fields.ForeignKeyField("models.HazardZoneModel", related_name="areas")),
                ("area", GeometryField("Polygon")),
            ],
            options={"table": "hazard_areas", "app": "models", "pk_attr": "id"},
        ),
        operations.CreateModel(
            name="EarthquakeModel",
            fields=[
                ("id", fields.BigIntField(primary_key=True)),
                ("agency", fields.CharEnumField(SeismicAgency, max_length=8)),
                ("code", fields.CharField(max_length=32)),
                ("occurred_at", fields.DatetimeField()),
                ("location", GeometryField("Point")),
                ("depth_kilometers", fields.FloatField(null=True)),
                ("magnitude", fields.FloatField(null=True)),
                ("reference", fields.TextField()),
                ("intensity", fields.TextField()),
            ],
            options={
                "table": "earthquakes",
                "app": "models",
                "pk_attr": "id",
                "unique_together": (("agency", "code"),),
            },
        ),
        operations.CreateModel(
            name="AirportObservationModel",
            fields=[
                ("id", fields.BigIntField(primary_key=True)),
                ("airport", fields.CharField(max_length=4)),
                ("airport_name", fields.TextField()),
                ("observed_at", fields.DatetimeField()),
                ("location", GeometryField("Point")),
                ("altitude_meters", fields.FloatField()),
                ("temperature_celsius", fields.FloatField(null=True)),
                ("wind_knots", fields.FloatField(null=True)),
                ("wind_direction_degrees", fields.SmallIntField(null=True)),
                ("report", fields.TextField()),
            ],
            options={
                "table": "airport_observations",
                "app": "models",
                "pk_attr": "id",
                "unique_together": (("airport", "observed_at"),),
            },
        ),
        operations.CreateModel(
            name="WeatherStationModel",
            fields=[
                ("code", fields.CharField(max_length=16, primary_key=True)),
                ("name", fields.TextField()),
                ("category", fields.CharField(max_length=16)),
                ("location", GeometryField("Point")),
                ("altitude_meters", fields.FloatField(null=True)),
                ("department", fields.TextField()),
                ("province", fields.TextField()),
                ("district", fields.TextField()),
            ],
            options={"table": "weather_stations", "app": "models", "pk_attr": "code"},
        ),
        operations.RunSQL("CREATE INDEX collection_runs_source ON collection_runs (source, finished_at)"),
        operations.RunSQL("CREATE INDEX places_level ON places (level)"),
        operations.RunSQL("CREATE INDEX places_area ON places USING gist (area)"),
        operations.RunSQL("CREATE INDEX hazard_zones_bulletin ON hazard_zones (bulletin_id)"),
        operations.RunSQL("CREATE INDEX hazard_areas_zone ON hazard_areas (zone_id)"),
        operations.RunSQL("CREATE INDEX hazard_areas_area ON hazard_areas USING gist (area)"),
        operations.RunSQL("CREATE INDEX earthquakes_occurred_at ON earthquakes (occurred_at)"),
        operations.RunSQL("CREATE INDEX earthquakes_location ON earthquakes USING gist (location)"),
        operations.RunSQL("CREATE INDEX airport_observations_observed_at ON airport_observations (observed_at)"),
        operations.RunSQL("CREATE INDEX weather_stations_location ON weather_stations USING gist (location)"),
    ]
