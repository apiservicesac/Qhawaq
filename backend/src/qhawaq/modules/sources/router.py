from __future__ import annotations

from datetime import UTC, datetime

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Request

from qhawaq.modules.access.request_quota import RequestQuota

from .repository import CollectionRunRepository
from .schemas import SourceResponse
from .source_catalog import SourceCatalog
from .source_report import SourceReport


class SourcesController:
    def __init__(self, runs: CollectionRunRepository) -> None:
        self.runs = runs
        self.router = APIRouter(prefix="/sources", tags=["sources"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route("", self.sources, methods=["GET"], summary="State of every data source")

    async def sources(self, request: Request) -> list[SourceResponse]:
        now = datetime.now(UTC)
        return [
            SourceResponse.of(SourceReport.of(source, await self.runs.history(source.name), now))
            for source in Ports.of(request.app).get(SourceCatalog).all()
        ]
