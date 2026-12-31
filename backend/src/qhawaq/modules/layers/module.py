from __future__ import annotations

from dooservice_kernel.config import Config
from dooservice_kernel.registry import Module
from fastapi import FastAPI

from .config import LayersConfig
from .published_reader import PublishedReader
from .router import LayersController


class LayersModule(Module):
    name = "layers"
    config_sections = (LayersConfig,)

    def __init__(self) -> None:
        self.routers = (LayersController().router,)

    async def on_startup(self, app: FastAPI) -> None:
        config: Config = app.state.config
        password = config.section(LayersConfig).reader_password
        if password:
            await PublishedReader().prepare(password)
