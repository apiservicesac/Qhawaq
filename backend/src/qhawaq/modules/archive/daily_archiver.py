from __future__ import annotations

from datetime import date
import logging

from qhawaq.shared.peru_time import PeruTime

from .constants import REVISED_DAYS
from .daily_dataset import DailyDataset
from .daily_dataset_catalog import DailyDatasetCatalog
from .table_archive import TableArchive


class DailyArchiver:
    """Writes each day of the datasets to the archive, and takes out of the database the days
    it no longer needs once their file is known to be complete."""

    def __init__(self, catalog: DailyDatasetCatalog, archive: TableArchive) -> None:
        self.catalog = catalog
        self.archive = archive
        self.log = logging.getLogger(__name__)

    async def archive_all(self) -> None:
        for dataset in self.catalog.datasets:
            try:
                await self.archive_dataset(dataset)
            except Exception:
                self.log.exception("%s could not be archived", dataset.name)

    async def archive_dataset(self, dataset: DailyDataset) -> None:
        today = PeruTime.today()
        for day in await dataset.days():
            if today - day <= REVISED_DAYS or not self.archive.holds(dataset.file_of(day)):
                await self.archive_day(dataset, day)
            elif today - day > dataset.kept_in_database:
                await self.retire_day(dataset, day)

    async def archive_day(self, dataset: DailyDataset, day: date) -> None:
        """A file never loses rows, as it would if the database had been emptied."""
        name = dataset.file_of(day)
        table = await dataset.read(day)
        if not self.archive.holds(name) or self.archive.count(name) <= table.num_rows:
            await self.archive.save(name, table, dataset.geometry)

    async def retire_day(self, dataset: DailyDataset, day: date) -> None:
        if self.archive.count(dataset.file_of(day)) >= (await dataset.read(day)).num_rows:
            await dataset.delete(day)
