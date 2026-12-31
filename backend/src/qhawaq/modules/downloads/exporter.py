from __future__ import annotations

import os
from pathlib import Path
from tempfile import mkstemp

from shapely import to_wkb
from shapely.geometry.base import BaseGeometry

from qhawaq.modules.archive.archive_storage import ArchiveStorage
from qhawaq.modules.archive.editions import Editions
from qhawaq.modules.sources.parsing_process import ParsingProcess
from qhawaq.shared.period import Period

from .constants import MOST_EXPORTS_AT_ONCE
from .dataset import Dataset
from .errors import ExportsBusyError, NothingToDownloadError
from .export_order import ExportOrder
from .export_writer import ExportWriter
from .file_format import FileFormat


class Exporter:
    """Prepares the files people download, a few at a time and in processes of its own, so
    they never delay the collection."""

    def __init__(self, storage: ArchiveStorage, process: ParsingProcess) -> None:
        self.storage = storage
        self.process = process
        self.running = 0

    async def start(self) -> None:
        await self.process.start()

    async def stop(self) -> None:
        await self.process.stop()

    async def export(
        self, dataset: Dataset, period: Period, zone: BaseGeometry | None, file_format: FileFormat
    ) -> Path:
        """A temporary file, that whoever asked for it removes."""
        files = [
            (day, self.storage.path(name))
            for day in period.days()
            if (name := Editions.nearest(self.storage.names(dataset.pattern(day))))
        ]
        if not files:
            raise NothingToDownloadError("The archive has nothing of that period")
        if self.running >= MOST_EXPORTS_AT_ONCE:
            raise ExportsBusyError("Too many files are being prepared; try again in a minute")
        descriptor, name = mkstemp(prefix="qhawaq_")
        os.close(descriptor)
        destination = Path(name)
        order = ExportOrder(dataset, files, None if zone is None else to_wkb(zone), file_format, destination)
        self.running += 1
        try:
            rows = await self.process.run(ExportWriter.write, order)
        except BaseException:
            destination.unlink(missing_ok=True)
            raise
        finally:
            self.running -= 1
        if not rows:
            destination.unlink()
            raise NothingToDownloadError("Nothing in that period touches the zone")
        return destination
