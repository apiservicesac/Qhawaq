from __future__ import annotations

from datetime import UTC, datetime
import gzip
from pathlib import Path

from pmtiles.reader import MmapSource, Reader
from pmtiles.tile import Compression, TileType
from shapely import Point, box
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.places.repository import PlaceRepository
from qhawaq.modules.places.terrain_tile import TerrainTile
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.tiles.boundary_tiles import BoundaryTiles
from qhawaq.modules.tiles.constants import BOUNDARIES_FILE
from qhawaq.modules.tiles.relief_tiles import ReliefTiles
from qhawaq.modules.tiles.tile_grid import TileGrid
from qhawaq.modules.tiles.tile_package import TilePackage
from qhawaq.modules.tiles.tile_upkeep import TileUpkeep
from qhawaq.shared.peru_time import PeruTime

from .public_api import PublicApi


class DrawnRelief:
    """Counts how many times the tiles are built, without downloading any."""

    file = BOUNDARIES_FILE

    def __init__(self) -> None:
        self.built = 0

    async def build(self, country: BaseGeometry) -> None:
        self.built += 1


class TestMapTiles:
    LIMA = Point(-77.03, -12.05)

    def test_a_tile_contains_the_point_it_was_found_by(self) -> None:
        for zoom in (0, 5, 10):
            assert box(*TerrainTile.holding(self.LIMA, zoom).bounds()).contains(self.LIMA)

    def test_only_the_tiles_that_touch_the_area_are_covered(self) -> None:
        tiles = TileGrid.covering(self.LIMA.buffer(0.01), 10)
        assert [tile.zoom for tile in tiles] == list(range(11))
        assert tiles[-1] == TerrainTile.holding(self.LIMA, 10)

    def test_a_package_gives_back_every_tile(self, tmp_path: Path) -> None:
        tiles = {tile: f"tile {tile}".encode() for tile in TileGrid.covering(box(-78, -13, -76, -11), 9)}
        package = TilePackage("Test", TileType.MVT, Compression.NONE, {"attribution": "Nobody"})
        package.write(tmp_path / "test.pmtiles", tiles, (-78, -13, -76, -11))
        with (tmp_path / "test.pmtiles").open("rb") as file:
            reader = Reader(MmapSource(file))
            assert all(reader.get(tile.zoom, tile.column, tile.row) == content for tile, content in tiles.items())
            assert (reader.header()["min_zoom"], reader.header()["max_zoom"]) == (0, 9)

    def test_the_relief_goes_on_beyond_the_border(self) -> None:
        tiles = ReliefTiles.tiles(self.LIMA.buffer(0.1))
        assert len(tiles) == len(set(tiles))
        assert TerrainTile.holding(Point(-77.03, -12.55), 10) in tiles
        far = Point(-60, 0)
        assert TerrainTile.holding(far, 7) in tiles
        assert TerrainTile.holding(far, 8) not in tiles

    async def test_boundaries_are_drawn_when_collected_and_only_once(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            runs = CollectionRunRepository()
            relief = DrawnRelief()
            upkeep = TileUpkeep(api.storage, runs, PlaceRepository(), BoundaryTiles(api.storage), relief)

            await upkeep.build_missing()
            assert not api.storage.holds(BOUNDARIES_FILE)

            moment = datetime.now(UTC)
            await runs.record_success("ign_boundaries", moment, moment, 2, None)
            await upkeep.build_missing()
            await upkeep.build_missing()
            assert relief.built == 1

        tile = TerrainTile.holding(self.LIMA, 6)
        with api.storage.path(BOUNDARIES_FILE).open("rb") as file:
            drawn = Reader(MmapSource(file)).get(tile.zoom, tile.column, tile.row)
        assert drawn is not None
        layers = gzip.decompress(drawn)
        assert b"departments" in layers
        assert "Cañete".encode() in layers
        assert b"districts" not in layers
