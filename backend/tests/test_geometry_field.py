from __future__ import annotations

from collections.abc import AsyncIterator

from dooservice_kernel.db import DatabaseEngine
import pytest
from shapely import MultiPolygon, Point, Polygon, get_srid, set_srid
from tortoise.exceptions import OperationalError

from qhawaq.database import QhawaqDatabase
from qhawaq.shared.coordinate_system_error import CoordinateSystemError
from qhawaq.shared.geometry_field import GeometryField

from .observed_place import ObservedPlace
from .temporary_database import TemporaryDatabase


class TestGeometryField:
    LIMA = Point(-77.0427934, -12.0463731)
    OUTSIDE = Point(-60, -30)
    WEB_MERCATOR = 3857
    AREA_WITH_HOLE = MultiPolygon(
        [
            Polygon(
                [(-78, -13), (-76, -13), (-76, -11), (-78, -11)],
                holes=[[(-77.9, -12.9), (-77.8, -12.9), (-77.8, -12.8), (-77.9, -12.8)]],
            )
        ]
    )

    @pytest.fixture(autouse=True)
    async def database(self) -> AsyncIterator[TemporaryDatabase]:
        async with TemporaryDatabase() as database:
            await QhawaqDatabase(database.url).migrate()
            engine = DatabaseEngine(database.url, [ObservedPlace.__module__])
            await engine.init()
            await engine.create_schemas()
            yield database
            await engine.close()

    async def test_a_stored_geometry_comes_back_identical(self) -> None:
        await ObservedPlace.create(name="Lima", area=self.AREA_WITH_HOLE, location=self.LIMA)

        stored = await ObservedPlace.get(name="Lima")

        assert stored.area.equals_exact(self.AREA_WITH_HOLE, tolerance=0)
        assert stored.location.equals_exact(self.LIMA, tolerance=0)
        assert get_srid(stored.area) == GeometryField.COORDINATE_SYSTEM

    async def test_an_absent_geometry_stays_absent(self) -> None:
        await ObservedPlace.create(name="Lima")

        assert (await ObservedPlace.get(name="Lima")).area is None

    async def test_postgis_answers_which_area_holds_a_point(self, database: TemporaryDatabase) -> None:
        await ObservedPlace.create(name="Lima", area=self.AREA_WITH_HOLE)

        assert await self.name_of_place_holding(self.LIMA, database) == "Lima"
        assert await self.name_of_place_holding(self.OUTSIDE, database) is None

    async def test_another_geometry_type_is_refused(self) -> None:
        with pytest.raises(OperationalError):
            await ObservedPlace.create(name="Lima", area=self.LIMA)

    async def test_another_coordinate_system_is_refused(self) -> None:
        with pytest.raises(CoordinateSystemError):
            await ObservedPlace.create(name="Lima", location=set_srid(self.LIMA, self.WEB_MERCATOR))

    async def name_of_place_holding(self, point: Point, database: TemporaryDatabase) -> object:
        return await database.fetch_value(
            "SELECT name FROM observed_places "
            f"WHERE ST_Intersects(area, ST_SetSRID(ST_MakePoint({point.x}, {point.y}), 4326))"
        )
