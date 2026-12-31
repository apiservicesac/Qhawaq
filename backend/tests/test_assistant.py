from __future__ import annotations

from pathlib import Path
from typing import Any

from qhawaq.modules.access.config import AccessConfig
from qhawaq.shared.peru_time import PeruTime

from .assisted_peru import AssistedPeru
from .known_questions import KnownQuestions


class TestAssistant:
    async def test_the_forty_questions_get_the_right_datum_with_its_source(self, tmp_path: Path) -> None:
        questions = KnownQuestions(PeruTime.today()).all()
        async with AssistedPeru(tmp_path, PeruTime.today()) as peru:
            answers = [await peru.ask(question.tool, question.arguments) for question in questions]

        wrong = {
            question.text: found
            for question, answer in zip(questions, answers, strict=True)
            if (found := question.found_in(answer) if "error" in question.facts or "error" not in answer else answer)
            != question.facts
        }
        assert len(questions) == 40
        assert wrong == {}
        for answer in answers:
            if "error" not in answer:
                sources = self.sources_in(answer)
                assert sources
                assert all(source["url"].startswith("https://") for source in sources)
                assert all("last_success_at" in source for source in sources)
                assert "not an official warning" in answer["notice"]

    async def test_the_tools_only_read_and_explain_themselves(self, tmp_path: Path) -> None:
        async with AssistedPeru(tmp_path, PeruTime.today()) as peru, peru.assistant() as client:
            tools = (await client.list_tools()).tools
            instructions = client.instructions

        assert len(tools) == 7
        assert all(tool.annotations and tool.annotations.read_only_hint for tool in tools)
        assert all(tool.description and tool.output_schema for tool in tools)
        assert instructions is not None
        assert "Never estimate" in instructions

    async def test_mistakes_explain_how_to_correct_them(self, tmp_path: Path) -> None:
        async with AssistedPeru(tmp_path, PeruTime.today()) as peru:
            unknown = await peru.ask("hazards_of_place", {"code": "99"})
            smaller = await peru.ask("places_at_risk", {"kind": "gully", "level": "province", "inside": "200104"})
            backwards = await peru.ask("find_earthquakes", {"start": "2026-02-02", "end": "2026-01-01"})
            invented = await peru.ask("places_at_risk", {"kind": "meteor"})

        assert unknown["error"] == "No place has the code 99"
        assert smaller["error"] == "The place 200104 is smaller than a province"
        assert backwards["error"]
        assert "river_flood" in invented["error"]

    async def test_an_address_that_asks_too_much_waits(self, tmp_path: Path) -> None:
        peru = AssistedPeru(tmp_path, PeruTime.today())
        peru.sections = (*peru.sections[:2], AccessConfig(assistant_queries_per_minute=2))
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        accepts = {"Accept": "application/json, text/event-stream"}
        async with peru:
            answers = [
                await peru.client.post("http://qhawaq.test/mcp", json=request, headers=accepts) for _ in range(3)
            ]

        assert [answer.status_code for answer in answers] == [200, 200, 429]
        assert answers[2].json()["code"] == "quota_exceeded"

    def sources_in(self, answer: Any) -> list[dict[str, Any]]:
        if isinstance(answer, list):
            return [source for part in answer for source in self.sources_in(part)]
        if not isinstance(answer, dict):
            return []
        own = [answer["source"]] if "source" in answer else answer.get("sources", [])
        return [*own, *(source for part in answer.values() for source in self.sources_in(part))]
