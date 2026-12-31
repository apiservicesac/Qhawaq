from __future__ import annotations

import msgspec

from .layer_shape import LayerShape
from .legend_class import LegendClass


class PublishedLayer(msgspec.Struct, frozen=True):
    """A view of the published schema and how it is drawn, with the colors of its agency.

    `column` is what the legend goes by, `moment` the column with the day and `tiles` where
    its vector tiles are, with the name of the layer inside them."""

    name: str
    title: str
    agency: str
    shape: LayerShape
    legend: tuple[LegendClass, ...]
    tiles: str
    tile_layer: str
    column: str = ""
    moment: str = ""
