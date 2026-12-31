from __future__ import annotations

from datetime import UTC, datetime, timedelta

from shapely import Point

from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.downloader import Downloader
from qhawaq.modules.sources.source import Source

from .constants import USGS_ADDRESS
from .earthquake import Earthquake
from .repository import EarthquakeRepository
from .revision_window import RevisionWindow
from .seismic_agency import SeismicAgency
from .usgs_answer import UsgsAnswer, UsgsFeature


class UsgsSource(Source):
    name = "usgs_earthquakes"
    title = "Earthquakes in and around Peru"
    agency = SeismicAgency.USGS
    server = "usgs"
    url = "https://earthquake.usgs.gov/earthquakes/map/"
    interval = timedelta(minutes=5)

    def __init__(self, downloader: Downloader, earthquakes: EarthquakeRepository, window: RevisionWindow) -> None:
        self.downloader = downloader
        self.earthquakes = earthquakes
        self.window = window

    async def collect(self) -> Collection:
        since = await self.window.start(SeismicAgency.USGS)
        answer = await self.downloader.read_json(
            USGS_ADDRESS,
            UsgsAnswer,
            {
                "format": "geojson",
                "eventtype": "earthquake",
                "starttime": f"{since:%Y-%m-%dT%H:%M:%S}",
                "minlatitude": "-19",
                "maxlatitude": "1",
                "minlongitude": "-82",
                "maxlongitude": "-68",
            },
        )
        found = [self.earthquake(feature) for feature in answer.features]
        await self.earthquakes.save(found)
        return Collection(len(found), await self.earthquakes.latest_moment(SeismicAgency.USGS))

    def earthquake(self, feature: UsgsFeature) -> Earthquake:
        longitude, latitude, depth = feature.geometry.coordinates
        return Earthquake(
            agency=SeismicAgency.USGS,
            code=feature.code,
            occurred_at=datetime.fromtimestamp(feature.properties.occurred_milliseconds / 1000, UTC),
            location=Point(longitude, latitude),
            depth_kilometers=depth,
            magnitude=feature.properties.magnitude,
            reference=feature.properties.place or "",
        )
