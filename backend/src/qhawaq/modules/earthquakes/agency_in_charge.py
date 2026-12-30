from __future__ import annotations

from qhawaq.modules.sources.repository import CollectionRunRepository

from .igp_source import IgpSource
from .seismic_agency import SeismicAgency


class AgencyInCharge:
    """The IGP, and the USGS while the IGP has failed several times in a row."""

    FAILURES_ALLOWED = 2

    def __init__(self, runs: CollectionRunRepository) -> None:
        self.runs = runs

    async def current(self) -> SeismicAgency:
        history = await self.runs.history(IgpSource.name)
        if history.consecutive_failures > self.FAILURES_ALLOWED:
            return SeismicAgency.USGS
        return SeismicAgency.IGP
