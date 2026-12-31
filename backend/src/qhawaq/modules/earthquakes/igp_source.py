from __future__ import annotations

from datetime import UTC, datetime, timedelta

from shapely import Point

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.source import Source

from .constants import IGP_ADDRESS, IGP_COLUMNS
from .earthquake import Earthquake
from .igp_answer import IgpAnswer, IgpAttributes
from .repository import EarthquakeRepository
from .revision_window import RevisionWindow
from .seismic_agency import SeismicAgency


class IgpSource(Source):
    name = "igp_earthquakes"
    title = "Reported earthquakes"
    agency = SeismicAgency.IGP
    server = "igp"
    url = "https://ultimosismo.igp.gob.pe/"
    interval = timedelta(minutes=2)

    def __init__(self, downloader: Downloader, earthquakes: EarthquakeRepository, window: RevisionWindow) -> None:
        self.downloader = downloader
        self.earthquakes = earthquakes
        self.window = window

    async def collect(self) -> Collection:
        since = await self.window.start(SeismicAgency.IGP)
        answer = await self.downloader.read_json(
            IGP_ADDRESS,
            IgpAnswer,
            {
                "where": f"{IGP_COLUMNS['occurred_milliseconds']} >= timestamp '{since:%Y-%m-%d %H:%M:%S}'",
                "outFields": ",".join(IGP_COLUMNS.values()),
                "orderByFields": f"{IGP_COLUMNS['occurred_milliseconds']} ASC",
                "returnGeometry": "false",
                "f": "json",
            },
        )
        found = [self.earthquake(feature.attributes) for feature in answer.features]
        await self.earthquakes.save(found)
        return Collection(len(found), await self.earthquakes.latest_moment(SeismicAgency.IGP))

    def earthquake(self, attributes: IgpAttributes) -> Earthquake:
        return Earthquake(
            agency=SeismicAgency.IGP,
            code=attributes.code,
            occurred_at=datetime.fromtimestamp(attributes.occurred_milliseconds / 1000, UTC),
            location=Point(attributes.longitude, attributes.latitude),
            depth_kilometers=attributes.depth,
            magnitude=attributes.magnitude,
            reference=attributes.reference or "",
            intensity=(attributes.intensity or "").strip(),
        )
