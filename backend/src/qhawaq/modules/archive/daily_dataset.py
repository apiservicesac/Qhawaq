from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date, timedelta
from typing import ClassVar

import pyarrow


class DailyDataset(ABC):
    """Rows of the database that are archived in one file a day. Days are Peru's."""

    name: ClassVar[str]
    geometry: ClassVar[str]
    kept_in_database: ClassVar[timedelta]

    @abstractmethod
    async def days(self) -> list[date]:
        """The days the database has rows of."""

    @abstractmethod
    async def read(self, day: date) -> pyarrow.Table: ...

    @abstractmethod
    async def delete(self, day: date) -> None: ...

    def file_of(self, day: date) -> str:
        return f"{self.name}/day={day}/{self.name}.parquet"
