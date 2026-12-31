from __future__ import annotations

from pathlib import Path

import pytest

from qhawaq.modules.layers.config import LayersConfig
from qhawaq.settings import QhawaqSettings


class TestSettings:
    FOLDER = Path(__file__).parent.parent

    @pytest.mark.parametrize("name", ["config.development.toml", "config.example.toml", "deploy/config.toml"])
    def test_each_file_of_the_repository_is_valid(self, name: str, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("QHAWAQ_CONFIG", str(self.FOLDER / name))
        monkeypatch.setenv("QHAWAQ__SERVER__PUBLIC_URL", "https://api.example.org")
        monkeypatch.setenv("QHAWAQ__DATABASE__URL", "postgres://qhawaq:password@database:5432/qhawaq")
        monkeypatch.setenv("QHAWAQ__SESSION__SECRET", "a-secret-only-for-tests-with-enough-characters")
        monkeypatch.setenv("QHAWAQ__LAYERS__READER_PASSWORD", "from the environment")
        assert QhawaqSettings.load().section(LayersConfig).reader_password == "from the environment"
