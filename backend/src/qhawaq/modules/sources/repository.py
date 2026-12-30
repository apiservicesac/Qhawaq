from __future__ import annotations

from datetime import datetime

from tortoise.functions import Max

from .models import CollectionRunModel
from .source_history import SourceHistory


class CollectionRunRepository:
    async def record_success(
        self, source: str, started_at: datetime, finished_at: datetime, records: int, data_time: datetime | None
    ) -> None:
        await CollectionRunModel.create(
            source=source,
            started_at=started_at,
            finished_at=finished_at,
            succeeded=True,
            records=records,
            data_time=data_time,
        )

    async def record_failure(self, source: str, started_at: datetime, finished_at: datetime, error: str) -> None:
        await CollectionRunModel.create(
            source=source, started_at=started_at, finished_at=finished_at, succeeded=False, error=error
        )

    async def history(self, source: str) -> SourceHistory:
        runs = CollectionRunModel.filter(source=source).order_by("-finished_at", "-id")
        latest = await runs.first()
        if latest is None:
            return SourceHistory()
        success = await runs.filter(succeeded=True).first()
        failures = runs.filter(succeeded=False)
        if success is None:
            return SourceHistory(last_attempt_at=latest.finished_at, consecutive_failures=await failures.count())
        return SourceHistory(
            last_attempt_at=latest.finished_at,
            last_success_at=success.finished_at,
            data_time=success.data_time,
            records=success.records,
            consecutive_failures=await failures.filter(finished_at__gt=success.finished_at).count(),
        )

    async def forget_before(self, moment: datetime) -> None:
        """The last success of each source stays, or a yearly one would be collected again."""
        successes = CollectionRunModel.filter(succeeded=True).group_by("source")
        kept = await successes.annotate(last=Max("id")).values_list("last", flat=True)
        await CollectionRunModel.filter(finished_at__lt=moment).exclude(id__in=kept).delete()
