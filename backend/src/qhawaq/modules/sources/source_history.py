from __future__ import annotations

from datetime import datetime

import msgspec


class SourceHistory(msgspec.Struct, frozen=True):
    """How a source has answered lately."""

    last_attempt_at: datetime | None = None
    last_success_at: datetime | None = None
    data_time: datetime | None = None
    records: int = 0
    consecutive_failures: int = 0
