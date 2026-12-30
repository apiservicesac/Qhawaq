from __future__ import annotations

from tortoise import fields
from tortoise.models import Model

from qhawaq.shared.geometry_field import GeometryField


class AirportObservationModel(Model):
    id = fields.BigIntField(primary_key=True)
    airport = fields.CharField(max_length=4)
    airport_name = fields.TextField()
    observed_at = fields.DatetimeField()
    location = GeometryField("Point")
    altitude_meters = fields.FloatField()
    temperature_celsius = fields.FloatField(null=True)
    wind_knots = fields.FloatField(null=True)
    wind_direction_degrees = fields.SmallIntField(null=True)
    report = fields.TextField()

    class Meta(Model.Meta):
        table = "airport_observations"
        unique_together = (("airport", "observed_at"),)


class WeatherStationModel(Model):
    code = fields.CharField(max_length=16, primary_key=True)
    name = fields.TextField()
    category = fields.CharField(max_length=16)
    location = GeometryField("Point")
    altitude_meters = fields.FloatField(null=True)
    department = fields.TextField()
    province = fields.TextField()
    district = fields.TextField()

    class Meta(Model.Meta):
        table = "weather_stations"
