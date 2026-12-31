from __future__ import annotations

from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import h3
import pyarrow
from shapely import Point, box

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.daily_archiver import DailyArchiver
from qhawaq.modules.archive.daily_dataset_catalog import DailyDatasetCatalog
from qhawaq.modules.archive.table_archive import TableArchive
from qhawaq.modules.earthquakes.earthquake import Earthquake
from qhawaq.modules.earthquakes.earthquake_dataset import EarthquakeDataset
from qhawaq.modules.earthquakes.models import EarthquakeModel
from qhawaq.modules.earthquakes.repository import EarthquakeRepository
from qhawaq.modules.earthquakes.seismic_agency import SeismicAgency
from qhawaq.modules.forecast.cell_forecast_archive import CellForecastArchive
from qhawaq.modules.hazards.bulletin_archive import BulletinArchive
from qhawaq.modules.hazards.bulletin_upkeep import BulletinUpkeep
from qhawaq.modules.hazards.cell_level_archive import CellLevelArchive
from qhawaq.modules.hazards.hazard_bulletin import HazardBulletin
from qhawaq.modules.hazards.hazard_kind import HazardKind
from qhawaq.modules.hazards.hazard_zone import HazardZone
from qhawaq.modules.hazards.repository import HazardRepository
from qhawaq.modules.places.cell_repository import CellRepository
from qhawaq.modules.places.territory_cell import TerritoryCell
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.modules.summaries.daily_summary import DailySummary
from qhawaq.shared.peru_time import PeruTime

from .archive_query import ArchiveQuery
from .migrated_database import MigratedDatabase


class ArchivedPeru:
    LIMA = Point(-77.03, -12.05)
    LIMA_CELL = h3.latlng_to_cell(-12.05, -77.03, 5)
    CUSCO_CELL = h3.latlng_to_cell(-13.52, -71.97, 5)

    def __init__(self, directory: Path) -> None:
        self.directory = directory
        self.archive = TableArchive(ArchiveStorage(directory))
        self.earthquakes = EarthquakeRepository()
        self.hazards = HazardRepository()
        self.bulletins = BulletinArchive(self.archive)
        self.levels = CellLevelArchive(self.archive)

    async def place_cells(self) -> None:
        await CellRepository().replace([TerritoryCell(self.LIMA_CELL, 150), TerritoryCell(self.CUSCO_CELL, 3700)])

    def earthquake(self, code: str, occurred_at: datetime, magnitude: float = 4.5) -> Earthquake:
        return Earthquake(SeismicAgency.IGP, code, occurred_at, self.LIMA, 40, magnitude, "Lima")

    def bulletin(self, day: date, forecast_day: int, level: int, collected_at: datetime) -> HazardBulletin:
        near = box(-77.05, -12.07, -77.01, -12.03)
        zones = [
            HazardZone(f"Nivel {number}", number, "", "", None, None, [near.buffer(0.01 * number)])
            for number in range(1, level + 1)
        ]
        return HazardBulletin(HazardKind.RIVER_FLOOD, forecast_day, day, "signature", collected_at, zones)

    def archiver(self) -> DailyArchiver:
        catalog = DailyDatasetCatalog()
        catalog.register(EarthquakeDataset(self.earthquakes))
        return DailyArchiver(catalog, self.archive)

    def upkeep(self, parsing: ParsingProcess) -> BulletinUpkeep:
        return BulletinUpkeep(self.hazards, self.bulletins, self.levels, CellRepository(), parsing)


class TestDailyArchiver:
    async def test_old_days_leave_the_database_only_after_they_are_archived(self, tmp_path: Path) -> None:
        peru = ArchivedPeru(tmp_path)
        now = datetime.now(UTC)
        old = now - timedelta(days=400)
        async with MigratedDatabase():
            await peru.earthquakes.save([peru.earthquake("old", old), peru.earthquake("new", now)])

            await peru.archiver().archive_all()
            assert await EarthquakeModel.all().count() == 2

            await peru.archiver().archive_all()
            assert await EarthquakeModel.all().values_list("code", flat=True) == ["new"]

        files = tmp_path / "earthquakes/*/*.parquet"
        assert ArchiveQuery.rows(f"SELECT code FROM '{files}' ORDER BY occurred_at") == [("old",), ("new",)]

    async def test_a_file_never_loses_rows(self, tmp_path: Path) -> None:
        peru = ArchivedPeru(tmp_path)
        noon = PeruTime.start_of(PeruTime.today()) + timedelta(hours=12)
        async with MigratedDatabase():
            await peru.earthquakes.save([peru.earthquake("first", noon), peru.earthquake("second", noon)])
            await peru.archiver().archive_all()
            await EarthquakeModel.filter(code="first").delete()
            await peru.archiver().archive_all()

        assert peru.archive.count(f"earthquakes/day={PeruTime.today()}/earthquakes.parquet") == 2

    async def test_an_interrupted_write_leaves_the_previous_file(self, tmp_path: Path) -> None:
        storage = ArchiveStorage(tmp_path)
        await TableArchive(storage).save("days/day.parquet", pyarrow.table({"value": [1]}))
        (tmp_path / "days/day.parquet.incomplete").write_bytes(b"cut in half")

        assert storage.names("days/*.parquet") == ["days/day.parquet"]
        assert TableArchive(storage).count("days/day.parquet") == 1


class TestBulletinUpkeep:
    async def test_a_bulletin_older_than_a_year_stays_only_in_the_archive(self, tmp_path: Path) -> None:
        peru = ArchivedPeru(tmp_path)
        parsing = ParsingProcess()
        today = PeruTime.today()
        yesterday, long_ago = today - timedelta(days=1), today - timedelta(days=400)
        now = datetime.now(UTC)
        async with MigratedDatabase() as database:
            await peru.place_cells()
            await peru.hazards.save(peru.bulletin(long_ago, 1, 3, now - timedelta(days=400)))
            await peru.hazards.save(peru.bulletin(yesterday, 1, 1, now - timedelta(days=1)))
            await peru.hazards.save(peru.bulletin(today, 1, 2, now))

            await peru.upkeep(parsing).run()
            assert await database.fetch_value("SELECT count(*) FROM hazard_bulletins") == 3

            await peru.upkeep(parsing).run()
            kept = await database.fetch_value("SELECT array_agg(valid_on ORDER BY valid_on) FROM hazard_bulletins")
            assert kept == [yesterday, today]
        await parsing.stop()

        files = tmp_path / "hazards/*/*/*.parquet"
        archived = ArchiveQuery.rows(f"SELECT day, max(level), count(*) FROM '{files}' GROUP BY day ORDER BY day")
        assert archived == [(long_ago, 3, 3), (yesterday, 1, 1), (today, 2, 2)]


class TestDailySummary:
    async def test_duckdb_answers_by_cell_and_day(self, tmp_path: Path) -> None:
        peru = ArchivedPeru(tmp_path)
        parsing = ParsingProcess()
        today = PeruTime.today()
        now = datetime.now(UTC)
        noon = PeruTime.start_of(today) + timedelta(hours=12)
        async with MigratedDatabase():
            await peru.place_cells()
            await peru.hazards.save(peru.bulletin(today, 2, 1, now - timedelta(days=1)))
            await peru.hazards.save(peru.bulletin(today, 1, 3, now))
            await peru.earthquakes.save([peru.earthquake("weak", noon, 4.1), peru.earthquake("strong", noon, 5.2)])
            await peru.upkeep(parsing).run()
            await DailySummary(
                peru.archive, CellRepository(), CellForecastArchive(peru.archive), peru.levels, peru.earthquakes
            ).write_recent()
        await parsing.stop()

        query = f"""
            SELECT cell, river_flood_level, gully_level, earthquakes,
                   earthquakes_within_100_kilometers, strongest_earthquake_magnitude
            FROM '{tmp_path}/cells/*/*.parquet' WHERE day = '{today}' ORDER BY earthquakes DESC
        """
        assert ArchiveQuery.rows(query) == [
            (ArchivedPeru.LIMA_CELL, 3, None, 2, 2, 5.2),
            (ArchivedPeru.CUSCO_CELL, 0, None, 0, 0, None),
        ]
