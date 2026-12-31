from __future__ import annotations

from datetime import timedelta

from shapely.geometry import shape

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.source import Source

from .constants import EONET_ADDRESS, EONET_BOX, FIRST_READING, REVISED_FOR
from .eonet_answer import EonetAnswer, EonetEvent
from .natural_event import NaturalEvent
from .repository import NaturalEventRepository


class EonetSource(Source):
    name = "nasa_eonet"
    title = "Natural events in and around Peru"
    agency = "NASA"
    server = "nasa"
    url = "https://eonet.gsfc.nasa.gov/"
    interval = timedelta(minutes=30)

    def __init__(self, downloader: Downloader, events: NaturalEventRepository) -> None:
        self.downloader = downloader
        self.events = events

    async def collect(self) -> Collection:
        window = FIRST_READING if await self.events.is_empty() else REVISED_FOR
        answer = await self.downloader.read_json(
            EONET_ADDRESS, EonetAnswer, {"status": "all", "bbox": EONET_BOX, "days": str(window.days)}
        )
        found = [self.event(entry) for entry in answer.events if entry.geometry and entry.categories]
        await self.events.save(found)
        return Collection(len(found), max((event.started_at for event in found), default=None))

    def event(self, entry: EonetEvent) -> NaturalEvent:
        latest = max(entry.geometry, key=lambda geometry: geometry.date)
        return NaturalEvent(
            code=entry.code,
            title=entry.title,
            category=entry.categories[0].category,
            url=entry.sources[0].url if entry.sources else entry.link,
            started_at=min(geometry.date for geometry in entry.geometry),
            closed_at=entry.closed,
            location=shape({"type": latest.type, "coordinates": latest.coordinates}).representative_point(),
        )
