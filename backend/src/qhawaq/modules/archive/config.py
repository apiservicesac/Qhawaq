from __future__ import annotations

from typing import ClassVar

import msgspec


class ArchiveConfig(msgspec.Struct, forbid_unknown_fields=True):
    section: ClassVar[str] = "archive"

    directory: str = "data/archive"
