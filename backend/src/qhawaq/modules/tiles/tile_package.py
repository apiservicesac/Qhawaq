from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from pmtiles.tile import Compression, TileType, zxy_to_tileid
from pmtiles.writer import Writer

from qhawaq.modules.places.terrain_tile import TerrainTile


class TilePackage:
    """A whole pyramid of tiles in one PMTiles file."""

    def __init__(self, name: str, tile_type: TileType, compression: Compression, details: Mapping[str, object]) -> None:
        self.name = name
        self.tile_type = tile_type
        self.compression = compression
        self.details = details

    def write(self, destination: Path, tiles: Mapping[TerrainTile, bytes]) -> None:
        numbered = sorted((zxy_to_tileid(tile.zoom, tile.column, tile.row), tile) for tile in tiles)
        with destination.open("wb") as file:
            writer = Writer(file)
            for number, tile in numbered:
                writer.write_tile(number, tiles[tile])
            writer.finalize(self.header(tiles), {"name": self.name, **self.details})

    def header(self, tiles: Mapping[TerrainTile, bytes]) -> dict[str, object]:
        """The format keeps degrees as whole numbers, ten million to each."""
        deepest = max(tile.zoom for tile in tiles)
        bounds = [tile.bounds() for tile in tiles if tile.zoom == deepest]
        west, south = (round(min(bound[side] for bound in bounds) * 1e7) for side in (0, 1))
        east, north = (round(max(bound[side] for bound in bounds) * 1e7) for side in (2, 3))
        return {
            "tile_type": self.tile_type,
            "tile_compression": self.compression,
            "min_lon_e7": west,
            "min_lat_e7": south,
            "max_lon_e7": east,
            "max_lat_e7": north,
            "center_zoom": 5,
            "center_lon_e7": (west + east) // 2,
            "center_lat_e7": (south + north) // 2,
        }
