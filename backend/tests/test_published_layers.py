from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree

import httpx2
import pytest

from qhawaq.modules.earthquakes.agency_in_charge import AgencyInCharge
from qhawaq.modules.geoserver.config import GeoserverConfig
from qhawaq.modules.geoserver.errors import GeoserverError
from qhawaq.modules.geoserver.geoserver_service import GeoserverService
from qhawaq.modules.geoserver.layer_publisher import LayerPublisher
from qhawaq.modules.geoserver.layer_style import LayerStyle
from qhawaq.modules.layers.constants import LAYERS
from qhawaq.modules.layers.published_reader import PublishedReader
from qhawaq.modules.sources.repository import CollectionRunRepository
from qhawaq.shared.peru_time import PeruTime

from .agency_server import AgencyServer
from .public_api import PublicApi


class TestPublishedLayers:
    CONFIG = GeoserverConfig(address="http://geoserver.test/geoserver", password="only-for-tests")

    async def test_every_layer_is_a_view_with_its_key_and_its_columns(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            answer = await api.get("/layers")
            for layer in LAYERS:
                key = await api.database.fetch_value(
                    f"SELECT pk_column FROM published.gt_pk_metadata WHERE table_name = '{layer.name}'"
                )
                columns = ", ".join(filter(None, (str(key), layer.column, layer.moment)))
                await api.database.fetch_value(f"SELECT count(*) FROM (SELECT {columns} FROM published.{layer.name})")
        assert [layer["name"] for layer in answer.json()] == [layer.name for layer in LAYERS]

    async def test_the_reader_sees_the_layers_and_not_the_tables(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            reader = PublishedReader()
            await reader.prepare("it's a password")
            await reader.prepare("another one")
            allowed = "SELECT has_table_privilege('qhawaq_reader', '{}', '{}')"
            assert await api.database.fetch_value(allowed.format("published.earthquakes", "SELECT")) is True
            assert await api.database.fetch_value(allowed.format("published.earthquakes", "INSERT")) is False
            assert await api.database.fetch_value(allowed.format("public.earthquakes", "SELECT")) is False

    async def test_the_nearest_bulletin_from_today_on_is_the_published_one(self, tmp_path: Path) -> None:
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            levels = await api.database.fetch_value("SELECT array_agg(level) FROM published.river_floods")
            tile = "SELECT length(published.hazard_tiles(5, 9, 17, '{}')) > 0"
            assert levels == [3]
            assert await api.database.fetch_value(tile.format('{"kind": "river_flood"}')) is True
            assert await api.database.fetch_value(tile.format('{"kind": "gully"}')) is False
            assert await api.database.fetch_value(tile.format('{"kind": "river_flood", "day": "nonsense"}')) is False

    async def test_a_tile_never_uses_a_plan_shared_by_every_day(self, tmp_path: Path) -> None:
        settings = "SELECT proconfig FROM pg_proc WHERE proname = 'hazard_tiles'"
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            assert await api.database.fetch_value(settings) == ["plan_cache_mode=force_custom_plan"]

    async def test_yesterday_is_published_only_when_asked_for(self, tmp_path: Path) -> None:
        yesterday = PeruTime.today() - timedelta(days=1)
        tile = "SELECT length(published.hazard_tiles(5, 9, 17, '{}')) > 0"
        async with PublicApi(tmp_path, yesterday) as api:
            asked = f'{{"kind": "river_flood", "day": "{yesterday}"}}'
            assert await api.database.fetch_value(tile.format(asked)) is True
            assert await api.database.fetch_value(tile.format('{"kind": "river_flood"}')) is False
            assert await api.database.fetch_value("SELECT count(*) FROM published.river_floods") == 0
            assert (await api.get("/hazards")).json() == []

    async def test_earthquakes_come_from_the_agency_in_charge(self, tmp_path: Path) -> None:
        runs = CollectionRunRepository()
        agencies = "SELECT coalesce(min(agency), 'USGS') FROM published.earthquakes"
        async with PublicApi(tmp_path, PeruTime.today()) as api:
            for failures in range(4):
                assert await api.database.fetch_value(agencies) == await AgencyInCharge(runs).current()
                moment = datetime.now(UTC)
                await runs.record_failure("igp_earthquakes", moment, moment, f"failure {failures}")
            assert await api.database.fetch_value(agencies) == "USGS"

    def test_styles_carry_the_colors_and_the_limits_of_the_legend(self) -> None:
        names = {"sld": "http://www.opengis.net/sld", "ogc": "http://www.opengis.net/ogc"}
        for layer in LAYERS:
            style = ElementTree.fromstring(LayerStyle(layer).render())
            rules = style.findall(".//sld:Rule", names)
            assert [rule.findtext("sld:Title", namespaces=names) for rule in rules] == [
                legend_class.label for legend_class in layer.legend
            ]
            for rule, legend_class in zip(rules, layer.legend, strict=True):
                assert legend_class.color in [
                    parameter.text for parameter in rule.iterfind(".//sld:CssParameter", names)
                ]
                limits = [str(value) for value in (legend_class.minimum, legend_class.below) if value is not None]
                assert [literal.text for literal in rule.iterfind(".//ogc:Literal", names)] == limits

    async def test_geoserver_starts_over_and_gets_every_layer(self) -> None:
        server = AgencyServer(lambda request: httpx2.Response(404 if request.method == "DELETE" else 201))
        geoserver = GeoserverService(self.CONFIG, server.transport())
        await LayerPublisher(geoserver, "postgres://reader:a%40b@database:5432/qhawaq").publish(LAYERS)
        await geoserver.close()

        assert server.requests[0].method == "DELETE"
        assert b'"a@b"' in server.requests[2].content
        created = [request for request in server.requests if request.url.path.endswith("/featuretypes")]
        assert len(created) == len(LAYERS)

    async def test_a_refusal_of_geoserver_stops_the_publication(self) -> None:
        server = AgencyServer(lambda request: httpx2.Response(401, text="wrong password"))
        geoserver = GeoserverService(self.CONFIG, server.transport())
        with pytest.raises(GeoserverError, match="answered 401: wrong password"):
            await LayerPublisher(geoserver, "postgres://reader@database/qhawaq").publish(LAYERS)
        await geoserver.close()
