from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from datetime import timedelta
from typing import ClassVar

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.source import Source

from .boundary_package import BoundaryPackage
from .boundary_reader import BoundaryReader
from .place import Place
from .place_level import PlaceLevel
from .repository import PlaceRepository
from .terrain_service import TerrainService


class BoundarySource(Source):
    name = "ign_limites"
    title = "Departamentos, provincias y distritos"
    agency = "IGN, publicado por OCHA"
    server = "humanitarian_data_exchange"
    interval = timedelta(days=365)

    DATASET = "https://data.humdata.org/api/3/action/package_show"
    DATASET_NAME = "cod-ab-per"
    FILE = "per_admin_boundaries.geojson.zip"
    FEWEST_EXPECTED: ClassVar[dict[PlaceLevel, int]] = {
        PlaceLevel.DEPARTMENT: 25,
        PlaceLevel.PROVINCE: 196,
        PlaceLevel.DISTRICT: 1873,
    }

    def __init__(
        self, downloader: Downloader, parsing: ParsingProcess, terrain: TerrainService, places: PlaceRepository
    ) -> None:
        self.downloader = downloader
        self.parsing = parsing
        self.terrain = terrain
        self.places = places

    async def collect(self) -> Collection:
        package = await self.downloader.read_json(self.DATASET, BoundaryPackage, {"id": self.DATASET_NAME})
        content = await self.downloader.read(package.address_of(self.FILE))
        places = await self.parsing.run(BoundaryReader().read, content)
        self.require_complete(places)
        altitudes = await self.terrain.altitudes({place.code: place.center for place in places})
        await self.places.save(places, altitudes)
        return Collection(len(places))

    def require_complete(self, places: Sequence[Place]) -> None:
        found = Counter(place.level for place in places)
        for level, fewest in self.FEWEST_EXPECTED.items():
            if found[level] < fewest:
                raise SourceDataError(f"Only {found[level]} of {fewest} places of level {level}")
