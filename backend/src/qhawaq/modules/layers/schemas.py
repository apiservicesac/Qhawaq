from __future__ import annotations

from dooservice_kernel.http import Response

from .layer_shape import LayerShape


class LegendClassResponse(Response):
    """Covers the values of the layer's column from `minimum` up to `below`, without reaching it."""

    label: str
    color: str
    opacity: float
    minimum: float | None
    below: float | None


class LayerResponse(Response):
    """`tiles` is the vector source in the tile server and `tile_layer` its layer inside.
    `column` is what the legend goes by and `moment` the one with the day or the hour."""

    name: str
    title: str
    agency: str
    shape: LayerShape
    column: str
    moment: str
    tiles: str
    tile_layer: str
    legend: list[LegendClassResponse]
