from __future__ import annotations

from collections.abc import Sequence

from msgspec.structs import asdict

from .models import NaturalEventModel
from .natural_event import NaturalEvent


class NaturalEventRepository:
    async def is_empty(self) -> bool:
        return not await NaturalEventModel.exists()

    async def save(self, events: Sequence[NaturalEvent]) -> None:
        await NaturalEventModel.bulk_create(
            [NaturalEventModel(**asdict(event)) for event in events],
            on_conflict=("code",),
            update_fields=("title", "category", "url", "started_at", "closed_at", "location"),
        )
