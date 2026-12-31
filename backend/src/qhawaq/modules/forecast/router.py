from __future__ import annotations

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Request
from starlette.responses import Response

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_catalog import SourceCatalog
from qhawaq.modules.sources.source_citations import SourceCitations

from .constants import FIELD_CACHE_SECONDS
from .field_reader import FieldReader
from .forecast_field import ForecastField
from .gfs_source import GfsSource
from .latest_forecast import LatestForecast
from .schemas import ForecastFieldResponse


class ForecastController:
    def __init__(self) -> None:
        self.router = APIRouter(prefix="/forecast", tags=["forecast"], dependencies=[Depends(RequestQuota.count_query)])
        self.router.add_api_route(
            "/{field}",
            self.field,
            methods=["GET"],
            summary="A field of the last forecast over the whole country",
            response_model=ForecastFieldResponse,
        )

    async def field(self, request: Request, field: ForecastField) -> Response:
        ports = Ports.of(request.app)
        cited = await SourceCitations(ports.get(SourceCatalog), CollectionRunRepository()).cite(GfsSource.name)
        source = CitationResponse.of(cited[GfsSource.name])
        content = await FieldReader(ports.get(LatestForecast)).read(field, source)
        return Response(
            content, media_type="application/json", headers={"Cache-Control": f"public, max-age={FIELD_CACHE_SECONDS}"}
        )
