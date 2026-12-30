from __future__ import annotations

from typing import ClassVar

import msgspec


class SourcesConfig(msgspec.Struct, forbid_unknown_fields=True):
    section: ClassVar[str] = "sources"

    collect: bool = True
    keep_runs_days: int = 30
