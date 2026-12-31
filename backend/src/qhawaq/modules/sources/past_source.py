from __future__ import annotations

from abc import ABC, abstractmethod
from typing import ClassVar

from qhawaq.shared.period import Period


class PastSource(ABC):
    """What an agency still gives of the days before the service began to collect."""

    name: ClassVar[str]

    @abstractmethod
    async def collect(self, period: Period) -> int:
        """Store what is missing of those days and tell how many records came. It can run again:
        it neither repeats nor replaces what is already stored."""
