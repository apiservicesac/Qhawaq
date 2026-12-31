from __future__ import annotations

from typing import ClassVar

import msgspec


class AccessConfig(msgspec.Struct, forbid_unknown_fields=True):
    """How much each address may use the API in a minute. Assistants have
    their own limit because one address speaks for everybody who uses that assistant."""

    section: ClassVar[str] = "access"

    queries_per_minute: int = 60
    downloads_per_minute: int = 10
    assistant_queries_per_minute: int = 300
