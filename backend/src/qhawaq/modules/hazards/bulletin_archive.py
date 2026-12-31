from __future__ import annotations

import pyarrow
from shapely import to_wkb

from qhawaq.modules.archive.table_archive import TableArchive

from .hazard_bulletin import HazardBulletin


class BulletinArchive:
    """Every bulletin ever collected, with one row for each area of its zones."""

    def __init__(self, archive: TableArchive) -> None:
        self.archive = archive

    def file_of(self, bulletin: HazardBulletin) -> str:
        return f"hazards/kind={bulletin.kind}/day={bulletin.valid_on}/{bulletin.edition()}.parquet"

    def holds(self, bulletin: HazardBulletin) -> bool:
        name = self.file_of(bulletin)
        areas = sum(len(zone.areas) for zone in bulletin.zones)
        return self.archive.holds(name) and self.archive.count(name) == areas

    async def save(self, bulletin: HazardBulletin) -> None:
        rows = [
            {
                "forecast_day": bulletin.forecast_day,
                "collected_at": bulletin.collected_at,
                "zone": number,
                "label": zone.label,
                "level": zone.level,
                "description": zone.description,
                "advice": zone.advice,
                "starts_at": zone.starts_at,
                "ends_at": zone.ends_at,
                "area": to_wkb(area),
            }
            for number, zone in enumerate(bulletin.zones, 1)
            for area in zone.areas
        ]
        await self.archive.save(self.file_of(bulletin), pyarrow.Table.from_pylist(rows, self.schema()), "area")

    def schema(self) -> pyarrow.Schema:
        moment = pyarrow.timestamp("us", "UTC")
        return pyarrow.schema(
            {
                "forecast_day": pyarrow.int16(),
                "collected_at": moment,
                "zone": pyarrow.int16(),
                "label": pyarrow.string(),
                "level": pyarrow.int16(),
                "description": pyarrow.string(),
                "advice": pyarrow.string(),
                "starts_at": moment,
                "ends_at": moment,
                "area": pyarrow.binary(),
            }
        )
