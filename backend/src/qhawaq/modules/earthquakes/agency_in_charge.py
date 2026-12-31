from __future__ import annotations

from qhawaq.modules.sources.repository import CollectionRunRepository

from .constants import IGP_FAILURES_BEFORE_USGS
from .igp_source import IgpSource
from .seismic_agency import SeismicAgency


class AgencyInCharge:
    """The IGP, and the USGS while the IGP has failed several times in a row."""

    def __init__(self, runs: CollectionRunRepository) -> None:
        self.runs = runs

    async def current(self) -> SeismicAgency:
        history = await self.runs.history(IgpSource.name)
        if history.consecutive_failures >= IGP_FAILURES_BEFORE_USGS:
            return SeismicAgency.USGS
        return SeismicAgency.IGP
