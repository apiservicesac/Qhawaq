from __future__ import annotations

from io import BytesIO
from zipfile import ZipFile

import msgspec
import numpy
import pytest
from rasterio.io import MemoryFile
from shapely import Point

from qhawaq.modules.places.altitude_reader import AltitudeReader
from qhawaq.modules.places.boundary_reader import BoundaryReader
from qhawaq.modules.places.place_level import PlaceLevel
from qhawaq.modules.places.terrain_tile import TerrainTile
from qhawaq.modules.sources.errors import SourceDataError


class TestPlaces:
    CUSCO = Point(-71.9785, -13.5167)

    def test_reads_the_three_levels_with_their_official_codes(self) -> None:
        square = {"type": "Polygon", "coordinates": [[[-72, -14], [-71, -14], [-71, -13], [-72, -13], [-72, -14]]]}
        content = BytesIO()
        with ZipFile(content, "w") as archive:
            for number, code in ((1, "PE08"), (2, "PE0801"), (3, "PE080101")):
                properties = {f"adm{number}_srcid": code, f"adm{number}_name": "Cusco"}
                collection = {"features": [{"properties": properties, "geometry": square}]}
                archive.writestr(f"per_admin{number}.geojson", msgspec.json.encode(collection))

        places = BoundaryReader().read(content.getvalue())

        assert [(place.code, place.level) for place in places] == [
            ("08", PlaceLevel.DEPARTMENT),
            ("0801", PlaceLevel.PROVINCE),
            ("080101", PlaceLevel.DISTRICT),
        ]
        assert {place.area.geom_type for place in places} == {"MultiPolygon"}

    def test_refuses_another_file(self) -> None:
        with pytest.raises(SourceDataError):
            BoundaryReader().read(b"not a zip")

    def test_reads_the_altitude_from_the_pixel_of_the_place(self) -> None:
        tile = TerrainTile.holding(self.CUSCO, 10)
        column, row = tile.pixel(self.CUSCO, 256)
        colors = numpy.zeros((3, 256, 256), dtype=numpy.uint8)
        colors[0] = 128
        colors[:, row, column] = (141, 71, 128)
        with MemoryFile() as file:
            with file.open(driver="PNG", width=256, height=256, count=3, dtype="uint8") as image:
                image.write(colors)
            content = file.read()

        assert AltitudeReader().read(content, tile, {"0801": self.CUSCO}) == {"0801": 3399.5}
