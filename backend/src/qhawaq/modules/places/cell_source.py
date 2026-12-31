from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping
from datetime import timedelta
from statistics import fmean

import h3
from shapely import Point

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.errors import SourceUnavailableError
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.source import Source

from .cell_repository import CellRepository
from .constants import CELL_RESOLUTION
from .repository import PlaceRepository
from .terrain_service import TerrainService
from .territory_cell import TerritoryCell
from .territory_reader import TerritoryReader


class CellSource(Source):
    """The cells every summary is made on, with the mean altitude of the points inside."""

    name = "terrain_cells"
    title = "Altitude of the H3 cells of Peru"
    agency = "Terrain Tiles"
    server = "terrain_tiles"
    url = "https://registry.opendata.aws/terrain-tiles/"
    interval = timedelta(days=365)

    def __init__(
        self, parsing: ParsingProcess, terrain: TerrainService, places: PlaceRepository, cells: CellRepository
    ) -> None:
        self.parsing = parsing
        self.terrain = terrain
        self.places = places
        self.cells = cells

    async def collect(self) -> Collection:
        areas = await self.places.department_areas()
        if not areas:
            raise SourceUnavailableError("The departments have not been collected yet")
        samples = await self.parsing.run(TerritoryReader.samples, areas)
        points = {sample: Point(*reversed(h3.cell_to_latlng(sample))) for sample in samples}
        cells = self.average(await self.terrain.altitudes(points))
        await self.cells.replace(cells)
        return Collection(len(cells))

    def average(self, altitudes: Mapping[str, float]) -> list[TerritoryCell]:
        by_cell: defaultdict[str, list[float]] = defaultdict(list)
        for sample, altitude in altitudes.items():
            by_cell[h3.cell_to_parent(sample, CELL_RESOLUTION)].append(altitude)
        return [TerritoryCell(cell, round(fmean(inside), 1)) for cell, inside in sorted(by_cell.items())]
