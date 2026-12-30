from __future__ import annotations

import msgspec


class StationProperties(msgspec.Struct, frozen=True):
    code: str = msgspec.field(name="codigo")
    name: str = msgspec.field(name="estacion")
    latitude: float = msgspec.field(name="latitud")
    longitude: float = msgspec.field(name="longitud")
    category: str | None = msgspec.field(name="categoria", default=None)
    altitude: float | None = msgspec.field(name="altitud", default=None)
    department: str | None = msgspec.field(name="departamento", default=None)
    province: str | None = msgspec.field(name="provincia", default=None)
    district: str | None = msgspec.field(name="distrito", default=None)
