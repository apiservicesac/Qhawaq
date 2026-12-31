from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from datetime import timedelta

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.source import Source

from .boundary_package import BoundaryPackage
from .boundary_reader import BoundaryReader
from .constants import BOUNDARY_DATASET, BOUNDARY_DATASET_ADDRESS, BOUNDARY_FILE, FEWEST_PLACES
from .place import Place
from .repository import PlaceRepository
from .terrain_service import TerrainService


class BoundarySource(Source):
    name = "ign_boundaries"
    title = "Departments, provinces and districts"
    agency = "IGN, published by OCHA"
    server = "humanitarian_data_exchange"
    url = "https://data.humdata.org/dataset/cod-ab-per"
    interval = timedelta(days=365)

    def __init__(
        self, downloader: Downloader, parsing: ParsingProcess, terrain: TerrainService, places: PlaceRepository
    ) -> None:
        self.downloader = downloader
        self.parsing = parsing
        self.terrain = terrain
        self.places = places

    async def collect(self) -> Collection:
        package = await self.downloader.read_json(BOUNDARY_DATASET_ADDRESS, BoundaryPackage, {"id": BOUNDARY_DATASET})
        content = await self.downloader.read(package.address_of(BOUNDARY_FILE))
        places = await self.parsing.run(BoundaryReader().read, content)
        self.require_complete(places)
        altitudes = await self.terrain.altitudes({place.code: place.center for place in places})
        await self.places.save(places, altitudes)
        return Collection(len(places))

    def require_complete(self, places: Sequence[Place]) -> None:
        found = Counter(place.level for place in places)
        for level, fewest in FEWEST_PLACES.items():
            if found[level] < fewest:
                raise SourceDataError(f"Only {found[level]} of {fewest} places of level {level}")
