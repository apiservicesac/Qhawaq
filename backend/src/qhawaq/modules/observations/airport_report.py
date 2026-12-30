from __future__ import annotations

import msgspec


class AirportReport(msgspec.Struct, frozen=True):
    """A METAR as the Aviation Weather Center answers it. A changing wind has the direction
    `VRB` in place of degrees."""

    airport: str = msgspec.field(name="icaoId")
    observed_seconds: int = msgspec.field(name="obsTime")
    latitude: float = msgspec.field(name="lat")
    longitude: float = msgspec.field(name="lon")
    altitude: float = msgspec.field(name="elev")
    report: str = msgspec.field(name="rawOb")
    airport_name: str = msgspec.field(name="name", default="")
    temperature: float | None = msgspec.field(name="temp", default=None)
    wind_speed: float | None = msgspec.field(name="wspd", default=None)
    wind_direction: int | str | None = msgspec.field(name="wdir", default=None)
