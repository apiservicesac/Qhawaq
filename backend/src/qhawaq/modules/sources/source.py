from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import timedelta
from typing import ClassVar

from .collection import Collection


class Source(ABC):
    """One dataset of one agency. Sources that share a `server` are visited one at a time;
    `url` is where people see the original."""

    name: ClassVar[str]
    title: ClassVar[str]
    agency: ClassVar[str]
    server: ClassVar[str]
    url: ClassVar[str]
    interval: ClassVar[timedelta]

    @abstractmethod
    async def collect(self) -> Collection:
        """Download, check and store what the source has now, or raise a `DomainError`."""
