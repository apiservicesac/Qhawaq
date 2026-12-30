from __future__ import annotations

from dooservice_kernel.config import Config
from dooservice_kernel.registry import ModuleRegistry

from qhawaq.modules.catalog import ModuleCatalog


class QhawaqSettings:
    PATH_VARIABLE = "QHAWAQ_CONFIG"
    OVERRIDE_PREFIX = "QHAWAQ"

    @classmethod
    def load(cls) -> Config:
        sections = ModuleRegistry(ModuleCatalog.enabled()).config_sections()
        return Config.load(sections, cls.PATH_VARIABLE, cls.OVERRIDE_PREFIX)
