from __future__ import annotations

from datetime import UTC, datetime

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Request

from .repository import CollectionRunRepository
from .schemas import SourceResponse
from .source_catalog import SourceCatalog
from .source_report import SourceReport


class SourcesController:
    def __init__(self, runs: CollectionRunRepository) -> None:
        self.runs = runs
        self.router = APIRouter(prefix="/fuentes", tags=["fuentes"])
        self.router.add_api_route("", self.sources, methods=["GET"], summary="Estado de cada fuente de datos")

    async def sources(self, request: Request) -> list[SourceResponse]:
        now = datetime.now(UTC)
        return [
            SourceResponse.of(SourceReport.of(source, await self.runs.history(source.name), now))
            for source in Ports.of(request.app).get(SourceCatalog).all()
        ]
