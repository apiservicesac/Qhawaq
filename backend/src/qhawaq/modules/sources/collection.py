from __future__ import annotations

from datetime import datetime

import msgspec


class Collection(msgspec.Struct, frozen=True):
    """What one visit to a source left: how many records it stored and the time they speak of."""

    records: int
    data_time: datetime | None = None
