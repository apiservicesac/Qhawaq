from __future__ import annotations

from typing import ClassVar

import msgspec


class AccessConfig(msgspec.Struct, forbid_unknown_fields=True):
    """How much each address may use the API in a minute."""

    section: ClassVar[str] = "access"

    queries_per_minute: int = 60
    downloads_per_minute: int = 10
