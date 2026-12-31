from __future__ import annotations

from fastapi import APIRouter, Depends

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.shared.kept_answer import KeptAnswer

from .constants import CACHE_SECONDS, LAYERS
from .schemas import LayerResponse


class LayersController:
    def __init__(self) -> None:
        self.router = APIRouter(
            prefix="/layers",
            tags=["layers"],
            dependencies=[Depends(RequestQuota.count_query), Depends(KeptAnswer(seconds=CACHE_SECONDS))],
        )
        self.router.add_api_route(
            "", self.layers, methods=["GET"], summary="Map layers, with their tiles and the colors of each agency"
        )

    async def layers(self) -> list[LayerResponse]:
        return [LayerResponse.model_validate(layer) for layer in LAYERS]
