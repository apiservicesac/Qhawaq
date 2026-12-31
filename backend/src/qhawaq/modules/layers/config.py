from __future__ import annotations

from typing import ClassVar

import msgspec


class LayersConfig(msgspec.Struct, forbid_unknown_fields=True):
    """The password of the user of Martin and GeoServer. Without it, that user is not created."""

    section: ClassVar[str] = "layers"

    reader_password: str = ""
