from __future__ import annotations

from datetime import date

import msgspec


class Dataset(msgspec.Struct, frozen=True):
    """Something that can be downloaded. `files` tells where the archive keeps each day, and
    `geometry` the column with the shapes, that a cell draws by itself."""

    name: str
    title: str
    source: str
    files: str
    geometry: str
    longest_days: int

    def pattern(self, day: date) -> str:
        return self.files.format(day=day)
