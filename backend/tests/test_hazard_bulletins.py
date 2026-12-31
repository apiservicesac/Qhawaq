from __future__ import annotations

from datetime import UTC, date, datetime
from pathlib import Path

import httpx2
import msgspec
import pytest

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.hazards.bulletin_archive import BulletinArchive
from qhawaq.modules.hazards.bulletin_collector import BulletinCollector
from qhawaq.modules.hazards.bulletin_reader import BulletinReader
from qhawaq.modules.hazards.constants import GULLY_LAYER, WEATHER_WARNING_LAYER
from qhawaq.modules.hazards.hazard_coverage import HazardCoverage
from qhawaq.modules.hazards.hazard_level import HazardLevel
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.sources.errors import SourceDataError
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.sources.senamhi_map_service import SenamhiMapService

from .agency_server import AgencyServer
from .migrated_database import MigratedDatabase


class SenamhiLayer:
    """A layer of gullies as SENAMHI answers it."""

    LIMA_SQUARE = ((-77, -12), (-76, -12), (-76, -11), (-77, -11), (-77, -12))
    CROSSED_LINES = ((-77, -12), (-76, -11), (-76, -12), (-77, -11), (-77, -12))
    IN_CHILE = ((-71, -40), (-70, -40), (-70, -39), (-71, -39), (-71, -40))

    def __init__(self, level: str = "Nivel 3", ring: tuple[tuple[int, int], ...] = LIMA_SQUARE) -> None:
        self.level = level
        self.ring = ring

    def content(self, with_geometry: bool = True) -> bytes:
        geometry = {"type": "MultiPolygon", "coordinates": [[self.ring]]} if with_geometry else None
        properties = {"nivel": self.level, "fecha": "2026-12-30Z", "descripcio": "Lluvia", "recomendac": None}
        feature = {"type": "Feature", "geometry": geometry, "properties": properties}
        return msgspec.json.encode({"type": "FeatureCollection", "features": [feature]})

    def answer(self, request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(200, content=self.content("propertyName" not in request.url.params))


class TestHazardBulletins:
    async def test_zones_are_downloaded_again_only_when_the_levels_change(self, tmp_path: Path) -> None:
        layer = SenamhiLayer()
        server = AgencyServer(layer.answer)
        async with MigratedDatabase() as database:
            parsing = ParsingProcess()
            service = SenamhiMapService(server.downloader())
            archive = BulletinArchive(TableArchive(ArchiveStorage(tmp_path)))
            collector = BulletinCollector(service, parsing, HazardRepository(), archive, HazardCoverage())

            first = await collector.collect(GULLY_LAYER)
            assert (first.records, len(server.requests)) == (1, 2)
            assert first.data_time == datetime(2026, 12, 30, 5, tzinfo=UTC)

            assert (await collector.collect(GULLY_LAYER)).records == 1
            assert len(server.requests) == 3

            layer.level = "Nivel 4"
            await collector.collect(GULLY_LAYER)
            await parsing.stop()

            assert len(server.requests) == 5
            assert await database.fetch_value("SELECT array_agg(level) FROM hazard_zones") == [4]
            assert await database.fetch_value("SELECT count(*) FROM hazard_bulletins") == 1
            assert await database.fetch_value("SELECT count(*) FROM hazard_areas") == 1

    def test_no_zones_is_a_bulletin_and_not_an_error(self) -> None:
        bulletin = BulletinReader(WEATHER_WARNING_LAYER).read(b'{"features": [], "crs": null}')
        assert bulletin.zones == []

    def test_crossed_lines_are_repaired(self) -> None:
        content = SenamhiLayer(ring=SenamhiLayer.CROSSED_LINES).content()
        bulletin = BulletinReader(GULLY_LAYER).read(content)
        assert bulletin.valid_on == date(2026, 12, 30)
        assert len(bulletin.zones[0].areas) == 2
        assert all(area.is_valid for area in bulletin.zones[0].areas)

    @pytest.mark.parametrize("content", [b"<ServiceException/>", SenamhiLayer(ring=SenamhiLayer.IN_CHILE).content()])
    def test_an_answer_that_cannot_be_true_is_refused(self, content: bytes) -> None:
        with pytest.raises(SourceDataError):
            BulletinReader(GULLY_LAYER).read(content)

    def test_levels_of_every_layer_become_numbers(self) -> None:
        labels = ("Nivel 3", "MUY ALTO", "2", "Rojo")
        assert [HazardLevel.number_of(label) for label in labels] == [3, 4, 2, None]
