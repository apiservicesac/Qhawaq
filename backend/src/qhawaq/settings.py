from __future__ import annotations

from dooservice_kernel.config import Config
from dooservice_kernel.registry import ModuleRegistry

from qhawaq.constants import CONFIG_OVERRIDE_PREFIX, CONFIG_PATH_VARIABLE
from qhawaq.modules.catalog import ModuleCatalog


class QhawaqSettings:
    @staticmethod
    def load() -> Config:
        sections = ModuleRegistry(ModuleCatalog.enabled()).config_sections()
        return Config.load(sections, CONFIG_PATH_VARIABLE, CONFIG_OVERRIDE_PREFIX)
