from __future__ import annotations

from typing import Any

import msgspec


class KnownQuestion(msgspec.Struct, frozen=True):
    """A question of a person, the tool that answers it and the facts the answer must have.
    Each fact goes by its path in the answer, as in `places.0.name` or `hazards.gully.status`."""

    text: str
    tool: str
    arguments: dict[str, Any]
    facts: dict[str, Any]

    def found_in(self, answer: dict[str, Any]) -> dict[str, Any]:
        return {path: self.value_at(answer, path) for path in self.facts}

    def value_at(self, answer: Any, path: str) -> Any:
        for step in path.split("."):
            answer = self.part_of(answer, step) if isinstance(answer, list) else answer[step]
        return answer

    @staticmethod
    def part_of(parts: list[Any], step: str) -> Any:
        if step.isdigit():
            return parts[int(step)]
        return next(part for part in parts if step in (part.get("kind"), part.get("name"), part.get("day")))
