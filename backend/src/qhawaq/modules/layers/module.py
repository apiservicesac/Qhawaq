from __future__ import annotations

from dooservice_kernel.registry import Module

from .router import LayersController


class LayersModule(Module):
    name = "layers"

    def __init__(self) -> None:
        self.routers = (LayersController().router,)
