from __future__ import annotations

import h3
import pytest
from shapely import Point

from qhawaq.modules.earthquakes.models import EarthquakeModel
from qhawaq.modules.summaries.earthquake_summary import EarthquakeSummary


class TestEarthquakeSummary:
    MARCONA = h3.latlng_to_cell(-15.36, -75.16, 5)
    IQUITOS = h3.latlng_to_cell(-3.75, -73.25, 5)

    def test_the_coast_counts_the_earthquakes_under_the_sea(self) -> None:
        near = EarthquakeModel(location=Point(-75.9, -15.4), magnitude=4.2)
        far_and_stronger = EarthquakeModel(location=Point(-76.9, -15.4), magnitude=6.0)
        unmeasured = EarthquakeModel(location=Point(-75.8, -15.4), magnitude=None)
        summary = EarthquakeSummary([near, far_and_stronger, unmeasured], [self.MARCONA, self.IQUITOS])

        columns = {name: column.to_pylist() for name, column in summary.columns().items()}

        assert columns["earthquakes"] == [0, 0]
        assert columns["earthquakes_within_100_kilometers"] == [2, 0]
        assert columns["strongest_earthquake_magnitude"] == [6.0, None]
        assert columns["strongest_earthquake_kilometers"] == [pytest.approx(187, abs=10), None]

    def test_a_day_without_earthquakes_counts_none(self) -> None:
        columns = EarthquakeSummary([], [self.MARCONA]).columns()

        assert columns["earthquakes_within_100_kilometers"].to_pylist() == [0]
        assert columns["strongest_earthquake_magnitude"].to_pylist() == [None]
