from __future__ import annotations

from collections.abc import Sequence

from dooservice_kernel.application import ApplicationBuilder
from dooservice_kernel.config import Config
from dooservice_kernel.profile import Profile
from dooservice_kernel.registry import Module

from qhawaq.modules.catalog import ModuleCatalog


class QhawaqApplication(ApplicationBuilder):
    PROFILE = Profile(
        title="Qhawaq",
        api_prefix="/v1",
        state_cookie="qhawaq_oauth_state",
        migrations="qhawaq.migrations",
    )

    def __init__(self, config: Config, modules: Sequence[Module] | None = None) -> None:
        super().__init__(
            config,
            ModuleCatalog.enabled() if modules is None else modules,
            profile=self.PROFILE,
        )
