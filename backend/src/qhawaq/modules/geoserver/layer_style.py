from __future__ import annotations

from xml.etree.ElementTree import Element, SubElement, tostring

from qhawaq.modules.layers.layer_shape import LayerShape
from qhawaq.modules.layers.legend_class import LegendClass
from qhawaq.modules.layers.published_layer import PublishedLayer

from .constants import BOUNDARY_WIDTH, POINT_OUTLINE, POINT_SIZE, STYLE_NAMESPACES


class LayerStyle:
    """The legend of a layer as an SLD, the style language of GeoServer. Each class is drawn
    over the ones before it, so the highest level is never hidden."""

    def __init__(self, layer: PublishedLayer) -> None:
        self.layer = layer

    def render(self) -> bytes:
        root = Element("StyledLayerDescriptor", STYLE_NAMESPACES)
        named = SubElement(root, "NamedLayer")
        SubElement(named, "Name").text = self.layer.name
        style = SubElement(named, "UserStyle")
        for legend_class in self.layer.legend:
            rule = SubElement(SubElement(style, "FeatureTypeStyle"), "Rule")
            SubElement(rule, "Title").text = legend_class.label
            self.add_filter(rule, legend_class)
            self.add_symbol(rule, legend_class)
        return tostring(root, encoding="utf-8", xml_declaration=True)

    def add_filter(self, rule: Element, legend_class: LegendClass) -> None:
        limits = [
            (operator, value)
            for operator, value in (
                ("ogc:PropertyIsGreaterThanOrEqualTo", legend_class.minimum),
                ("ogc:PropertyIsLessThan", legend_class.below),
            )
            if value is not None
        ]
        if not limits:
            return
        condition = SubElement(rule, "ogc:Filter")
        if len(limits) > 1:
            condition = SubElement(condition, "ogc:And")
        for operator, value in limits:
            comparison = SubElement(condition, operator)
            SubElement(comparison, "ogc:PropertyName").text = self.layer.column
            SubElement(comparison, "ogc:Literal").text = str(value)

    def add_symbol(self, rule: Element, legend_class: LegendClass) -> None:
        match self.layer.shape:
            case LayerShape.AREA:
                self.add_fill(SubElement(rule, "PolygonSymbolizer"), legend_class)
            case LayerShape.BOUNDARY:
                self.add_stroke(SubElement(rule, "PolygonSymbolizer"), legend_class.color, BOUNDARY_WIDTH)
            case LayerShape.POINT:
                graphic = SubElement(SubElement(rule, "PointSymbolizer"), "Graphic")
                mark = SubElement(graphic, "Mark")
                SubElement(mark, "WellKnownName").text = "circle"
                self.add_fill(mark, legend_class)
                self.add_stroke(mark, POINT_OUTLINE, "0.5")
                SubElement(graphic, "Size").text = POINT_SIZE

    def add_fill(self, symbol: Element, legend_class: LegendClass) -> None:
        fill = SubElement(symbol, "Fill")
        SubElement(fill, "CssParameter", name="fill").text = legend_class.color
        SubElement(fill, "CssParameter", name="fill-opacity").text = str(legend_class.opacity)

    def add_stroke(self, symbol: Element, color: str, width: str) -> None:
        stroke = SubElement(symbol, "Stroke")
        SubElement(stroke, "CssParameter", name="stroke").text = color
        SubElement(stroke, "CssParameter", name="stroke-width").text = width
