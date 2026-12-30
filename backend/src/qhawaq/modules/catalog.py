from __future__ import annotations

from dooservice_kernel.registry import Module


class ModuleCatalog:
    """The only place that names every module. Each one imports only from those before it."""

    @staticmethod
    def enabled() -> list[Module]:
        return []
