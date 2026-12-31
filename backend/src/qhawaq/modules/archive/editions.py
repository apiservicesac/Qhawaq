from __future__ import annotations

from collections.abc import Sequence


class Editions:
    """The files of one day are named by the days ahead they speak from and the moment they
    were collected."""

    @staticmethod
    def nearest(names: Sequence[str]) -> str | None:
        """The one written from nearest to the day and, among those, the last."""
        if len(names) < 2:
            return next(iter(names), None)
        nearest = min(names).rsplit("_", 1)[0]
        return max(name for name in names if name.startswith(f"{nearest}_"))
