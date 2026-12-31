from __future__ import annotations

from typing import ClassVar

import msgspec


class GeoserverConfig(msgspec.Struct, forbid_unknown_fields=True):
    """`database_url` is how GeoServer reaches the database, with the user that only reads."""

    section: ClassVar[str] = "geoserver"

    address: str = ""
    user: str = "admin"
    password: str = ""
    database_url: str = ""
