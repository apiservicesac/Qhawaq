from __future__ import annotations

from collections.abc import Sequence
from itertools import groupby
from operator import attrgetter

from .errors import DuplicatedSourceError
from .source import Source


class SourceCatalog:
    """Every source the modules registered at start."""

    def __init__(self) -> None:
        self.sources: dict[str, Source] = {}

    def register(self, *sources: Source) -> None:
        for source in sources:
            if source.name in self.sources:
                raise DuplicatedSourceError(f"{source.name} is registered twice")
            self.sources[source.name] = source

    def all(self) -> list[Source]:
        return list(self.sources.values())

    def by_server(self) -> dict[str, Sequence[Source]]:
        server = attrgetter("server")
        return {name: list(sources) for name, sources in groupby(sorted(self.all(), key=server), key=server)}
