from __future__ import annotations

from contextlib import AsyncExitStack
from datetime import UTC, date, datetime
from pathlib import Path
from types import TracebackType
from typing import Self

from dooservice_kernel.config import Config
from dooservice_kernel.sections import DatabaseConfig, SessionConfig
import h3
from httpx import ASGITransport, AsyncClient, Response
import numpy
import pyarrow
from rasterio import MemoryFile
from shapely import MultiPolygon, Point, box

from qhawaq.application import QhawaqApplication
from qhawaq.modules.access.config import AccessConfig
from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.config import ArchiveConfig
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.earthquakes.earthquake import Earthquake
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.earthquakes.seismic_agency import SeismicAgency
from qhawaq.modules.forecast.forecast_grid import ForecastGrid
from qhawaq.modules.forecast.forecast_run import ForecastRun
from qhawaq.modules.forecast.forecast_store import ForecastStore
from qhawaq.modules.hazards.bulletin_archive import BulletinArchive
from qhawaq.modules.hazards.hazard_bulletin import HazardBulletin
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.hazards.hazard_zone import HazardZone
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.places.constants import CELL_RESOLUTION, TERRAIN_ZOOM
from qhawaq.modules.places.models import PlaceModel
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.places.terrain_tile import TerrainTile
from qhawaq.modules.sources.config import SourcesConfig

from .temporary_database import TemporaryDatabase


class PublicApi:
    """The whole application over a square Lima with a flood in its center, as its users see it."""

    LIMA = Point(-77.03, -12.05)
    CELL = h3.latlng_to_cell(-12.05, -77.03, CELL_RESOLUTION)

    def __init__(self, directory: Path, today: date, queries: int = 1000, downloads: int = 1000) -> None:
        self.today = today
        self.storage = ArchiveStorage(directory)
        self.archive = TableArchive(self.storage)
        self.database = TemporaryDatabase()
        self.sections = (
            SourcesConfig(collect=False),
            ArchiveConfig(directory=str(directory)),
            AccessConfig(queries_per_minute=queries, downloads_per_minute=downloads),
        )
        self.opened = AsyncExitStack()

    async def __aenter__(self) -> Self:
        await self.opened.enter_async_context(self.database)
        config = Config(
            SessionConfig(secret="only-for-tests"),
            database=DatabaseConfig(url=self.database.url),
            sections=self.sections,
        )
        self.application = QhawaqApplication(config).build()
        await self.opened.enter_async_context(self.application.router.lifespan_context(self.application))
        self.client = await self.opened.enter_async_context(
            AsyncClient(transport=ASGITransport(self.application), base_url="http://qhawaq.test/v1")
        )
        await self.fill()
        return self

    async def __aexit__(
        self,
        error_type: type[BaseException] | None,
        error: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.opened.aclose()

    async def get(self, path: str, **parameters: str | int | float) -> Response:
        return await self.client.get(path, params=parameters or None)

    async def fill(self) -> None:
        for code, level, name in (("15", PlaceLevel.DEPARTMENT, "Lima"), ("1505", PlaceLevel.PROVINCE, "Cañete")):
            await PlaceModel.create(
                code=code,
                level=level,
                name=name,
                area=MultiPolygon([box(-77.5, -12.5, -76.5, -11.5)]),
                center=self.LIMA,
                cell=self.CELL,
                altitude_meters=150,
                square_kilometers=12_000,
            )
        await self.save_bulletin(forecast_day=2, level=1)
        await self.save_bulletin(forecast_day=1, level=3)
        moment = datetime.now(UTC)
        await EarthquakeRepository().save(
            [
                Earthquake(SeismicAgency.IGP, "near", moment, Point(-77.1, -12.1), 40, 4.5, "Lima"),
                Earthquake(SeismicAgency.IGP, "far", moment, Point(-71.0, -16.0), 40, 6.5, "Arequipa"),
            ]
        )
        self.save_terrain(self.LIMA)
        row = {"cell": [self.CELL, h3.latlng_to_cell(-13.52, -71.97, CELL_RESOLUTION)], "gully_level": [3, None]}
        await self.archive.save(f"cells/day={self.today}/cells.parquet", pyarrow.table(row))

    async def save_forecast(self) -> None:
        shape = (len(ForecastGrid.latitudes()), len(ForecastGrid.longitudes()))
        grids = numpy.full((2, *shape), 20.12)
        issued_at = datetime(2026, 12, 30, 18, tzinfo=UTC)
        run = ForecastRun(issued_at, [3, 6], grids, grids, grids, grids, numpy.full(shape, 100.0))
        await ForecastStore(self.storage).save(run)

    async def save_bulletin(self, forecast_day: int, level: int) -> None:
        flooded = box(-77.05, -12.07, -77.01, -12.03)
        zone = HazardZone(f"Nivel {level}", level, "Lluvia", "", None, None, [flooded])
        bulletin = HazardBulletin(
            kind=HazardKind.RIVER_FLOOD,
            forecast_day=forecast_day,
            valid_on=self.today,
            signature=str(level),
            collected_at=datetime.now(UTC),
            zones=[zone],
        )
        await BulletinArchive(self.archive).save(bulletin)
        await HazardRepository().save(bulletin)

    def save_terrain(self, point: Point) -> None:
        """A tile where everything is 100 meters high."""
        tile = TerrainTile.holding(point, TERRAIN_ZOOM)
        colors = numpy.stack([numpy.full((256, 256), value, numpy.uint8) for value in (128, 100, 0)])
        with MemoryFile() as memory:
            with memory.open(driver="PNG", width=256, height=256, count=3, dtype="uint8") as image:
                image.write(colors)
            content = memory.read()
        name = f"terrain/{tile.zoom}/{tile.column}/{tile.row}.png"
        self.storage.save(name, lambda location: location.write_bytes(content))
