from __future__ import annotations

from dooservice_kernel.config import Config
from dooservice_kernel.network import NetworkConfig
from dooservice_kernel.ports import Ports
from dooservice_kernel.registry import Module
from dooservice_kernel.throttle import Throttle
from fastapi import FastAPI

from .config import AccessConfig


class AccessModule(Module):
    name = "access"
    config_sections = (AccessConfig, NetworkConfig)
    provides = (Config, Throttle)

    async def on_startup(self, app: FastAPI) -> None:
        ports = Ports.of(app)
        ports.provide(Config, app.state.config)
        ports.provide(Throttle, Throttle())
