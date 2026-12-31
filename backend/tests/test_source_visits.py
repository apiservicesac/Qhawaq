from __future__ import annotations

from datetime import UTC, datetime, timedelta

from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.earthquakes.igp_source import IgpSource
from qhawaq.modules.earthquakes.seismic_agency import SeismicAgency
from qhawaq.modules.sources.collection import Collection
from qhawaq.modules.sources.errors import SourceUnavailableError
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.modules.sources.server_visits import ServerVisits
from qhawaq.modules.sources.source import Source
from qhawaq.modules.sources.source_collector import SourceCollector
from qhawaq.modules.sources.source_report import SourceReport
from qhawaq.modules.sources.source_state import SourceState
from qhawaq.modules.sources.visit_schedule import VisitSchedule

from .migrated_database import MigratedDatabase


class FallenSource(Source):
    name = "fallen"
    title = "Fallen"
    agency = "Test"
    server = "test"
    url = "https://agency.test/"
    interval = timedelta(hours=3)

    async def collect(self) -> Collection:
        raise ExceptionGroup("downloads", [SourceUnavailableError("answered 503")])


class HealthySource(Source):
    name = "healthy"
    title = "Healthy"
    agency = "Test"
    server = "test"
    url = "https://agency.test/"
    interval = timedelta(hours=3)

    def __init__(self) -> None:
        self.visits = 0

    async def collect(self) -> Collection:
        self.visits += 1
        return Collection(7)


class TestSourceVisits:
    async def test_a_fallen_source_is_marked_and_the_next_one_is_still_visited(self) -> None:
        async with MigratedDatabase() as database:
            runs = CollectionRunRepository()
            healthy = HealthySource()
            visits = ServerVisits([FallenSource(), healthy], runs, SourceCollector(runs), VisitSchedule())

            await visits.visit_due()
            await visits.visit_due()

            now = datetime.now(UTC)
            fallen_report = SourceReport.of(FallenSource(), await runs.history("fallen"), now)
            healthy_report = SourceReport.of(healthy, await runs.history("healthy"), now)
            assert fallen_report.state == SourceState.FAILING
            assert healthy_report.state == SourceState.CURRENT
            assert healthy_report.history.records == 7
            assert healthy.visits == 1
            stored = await database.fetch_value("SELECT error FROM collection_runs WHERE source = 'fallen'")
            assert stored == "SourceUnavailableError: answered 503"

    async def test_cleanup_keeps_the_last_success_of_each_source(self) -> None:
        async with MigratedDatabase():
            runs = CollectionRunRepository()
            long_ago = datetime.now(UTC) - timedelta(days=200)
            await runs.record_success("yearly", long_ago - timedelta(days=1), long_ago - timedelta(days=1), 1, None)
            await runs.record_success("yearly", long_ago, long_ago, 2, None)
            await runs.record_failure("gone", long_ago, long_ago, "answered 503")

            await runs.forget_before(datetime.now(UTC) - timedelta(days=30))

            assert (await runs.history("yearly")).records == 2
            assert (await runs.history("gone")).last_attempt_at is None

    async def test_usgs_takes_over_after_three_failures_of_the_igp(self) -> None:
        async with MigratedDatabase():
            runs = CollectionRunRepository()
            agency = AgencyInCharge(runs)
            now = datetime.now(UTC)
            for _failure in range(2):
                await runs.record_failure(IgpSource.name, now, now, "answered 503")
            assert await agency.current() == SeismicAgency.IGP

            await runs.record_failure(IgpSource.name, now, now, "answered 503")
            assert await agency.current() == SeismicAgency.USGS

            later = now + timedelta(minutes=2)
            await runs.record_success(IgpSource.name, later, later, 1, None)
            assert await agency.current() == SeismicAgency.IGP


class TestVisitSchedule:
    def test_waits_longer_after_each_failure_and_never_past_the_interval(self) -> None:
        schedule = VisitSchedule()
        waits = [schedule.wait(timedelta(minutes=10), failures) for failures in (0, 1, 2, 3, 4, 5, 500)]
        assert [wait.total_seconds() / 60 for wait in waits] == [10, 1, 2, 4, 8, 10, 10]
