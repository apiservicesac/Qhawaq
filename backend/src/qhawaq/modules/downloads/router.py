from __future__ import annotations

from datetime import date
from typing import Annotated

from dooservice_kernel.ports import Ports
from fastapi import APIRouter, Depends, Query, Request
from starlette.background import BackgroundTask
from starlette.responses import FileResponse

from qhawaq.modules.access.request_quota import RequestQuota
from qhawaq.modules.places.zone_reader import ZoneReader
from qhawaq.shared.period import Period
from qhawaq.shared.peru_time import PeruTime

from .constants import DATASETS, EXTENSIONS, LONGEST_GEOJSON_DAYS, MEDIA_TYPES
from .errors import UnknownDatasetError
from .exporter import Exporter
from .file_format import FileFormat
from .schemas import DatasetResponse


class DownloadsController:
    def __init__(self, zones: ZoneReader) -> None:
        self.zones = zones
        self.router = APIRouter(prefix="/downloads", tags=["downloads"])
        self.router.add_api_route(
            "",
            self.datasets,
            methods=["GET"],
            summary="What can be downloaded",
            dependencies=[Depends(RequestQuota.count_query)],
        )
        self.router.add_api_route(
            "/{dataset}",
            self.download,
            methods=["GET"],
            summary="A dataset in one file, by zone and dates",
            response_class=FileResponse,
            dependencies=[Depends(RequestQuota.count_download)],
        )

    async def datasets(self) -> list[DatasetResponse]:
        return [DatasetResponse.model_validate(dataset) for dataset in DATASETS.values()]

    async def download(
        self,
        request: Request,
        dataset: str,
        file_format: Annotated[FileFormat, Query(alias="format")] = FileFormat.CSV,
        start: Annotated[date | None, Query(description="First day in Peru. Today by default")] = None,
        end: Annotated[date | None, Query(description="Last day in Peru. The first one by default")] = None,
        place: Annotated[str | None, Query(max_length=6, description="Ubigeo")] = None,
        box: Annotated[str | None, Query(max_length=100, description="west,south,east,north")] = None,
        polygon: Annotated[
            str | None, Query(max_length=4000, description="Its corners, as longitude,latitude;longitude,latitude;…")
        ] = None,
    ) -> FileResponse:
        """Areas come whole when they touch the zone. Without a zone, it is the whole country."""
        if dataset not in DATASETS:
            raise UnknownDatasetError(f"There is no dataset {dataset}")
        chosen = DATASETS[dataset]
        first = start or PeruTime.today()
        longest = min(chosen.longest_days, LONGEST_GEOJSON_DAYS if file_format is FileFormat.GEOJSON else 366)
        period = Period.of(first, end or first, longest)
        zone = await self.zones.optional(place, box, polygon)
        file = await Ports.of(request.app).get(Exporter).export(chosen, period, zone, file_format)
        return FileResponse(
            file,
            media_type=MEDIA_TYPES[file_format],
            filename=f"qhawaq_{dataset}_{period.start}_{period.end}.{EXTENSIONS[file_format]}",
            background=BackgroundTask(file.unlink, missing_ok=True),
        )
