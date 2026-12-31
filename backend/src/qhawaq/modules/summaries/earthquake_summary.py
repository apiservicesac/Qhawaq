from __future__ import annotations

from collections.abc import Sequence

import h3
import numpy
import pyarrow

from qhawaq.modules.earthquakes.models import EarthquakeModel
from qhawaq.modules.places.constants import CELL_RESOLUTION

from .constants import EARTH_RADIUS_KILOMETERS, FELT_KILOMETERS, NEARBY_KILOMETERS


class EarthquakeSummary:
    """The earthquakes of a day as each cell has them around. The coast feels those under the
    sea, where there are no cells, so distance counts and not only the cell of the epicenter."""

    def __init__(self, earthquakes: Sequence[EarthquakeModel], cells: Sequence[str]) -> None:
        self.cells = cells
        self.epicenters = [earthquake.location.centroid for earthquake in earthquakes]
        self.magnitudes = numpy.array([earthquake.magnitude or numpy.nan for earthquake in earthquakes], dtype=float)

    def columns(self) -> dict[str, pyarrow.Array]:
        inside = [h3.latlng_to_cell(point.y, point.x, CELL_RESOLUTION) for point in self.epicenters]
        distances = self.distances()
        magnitudes = numpy.where((distances <= FELT_KILOMETERS) & ~numpy.isnan(self.magnitudes), self.magnitudes, 0)
        with_none = numpy.column_stack([numpy.zeros(len(self.cells)), magnitudes])
        strongest = with_none.argmax(axis=1)
        absent = strongest == 0
        nearest = numpy.column_stack([numpy.zeros(len(self.cells)), distances])
        rows = numpy.arange(len(self.cells))
        return {
            "earthquakes": pyarrow.array([inside.count(cell) for cell in self.cells], pyarrow.int16()),
            "earthquakes_within_100_kilometers": pyarrow.array(
                (distances <= NEARBY_KILOMETERS).sum(axis=1), pyarrow.int16()
            ),
            "strongest_earthquake_magnitude": pyarrow.array(with_none[rows, strongest], mask=absent),
            "strongest_earthquake_kilometers": pyarrow.array(nearest[rows, strongest].round(1), mask=absent),
        }

    def distances(self) -> numpy.ndarray:
        """From the center of each cell, in rows, to each epicenter, in columns."""
        centers = numpy.radians([h3.cell_to_latlng(cell) for cell in self.cells])
        points = numpy.radians(numpy.array([(point.y, point.x) for point in self.epicenters]).reshape(-1, 2))
        latitudes, longitudes = centers[:, None, 0], centers[:, None, 1]
        half_chords = (
            numpy.sin((latitudes - points[:, 0]) / 2) ** 2
            + numpy.cos(latitudes) * numpy.cos(points[:, 0]) * numpy.sin((longitudes - points[:, 1]) / 2) ** 2
        )
        return 2 * EARTH_RADIUS_KILOMETERS * numpy.arcsin(numpy.sqrt(half_chords))
