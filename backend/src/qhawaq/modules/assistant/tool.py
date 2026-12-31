from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Protocol


class AssistantTool(Protocol):
    """Something an assistant can ask. The description is all it reads to choose it."""

    name: str
    title: str
    description: str

    @property
    def answer(self) -> Callable[..., Awaitable[object]]: ...
