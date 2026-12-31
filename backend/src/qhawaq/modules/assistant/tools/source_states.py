from __future__ import annotations

from qhawaq.modules.sources.schemas import CitationResponse
from qhawaq.modules.sources.source_catalog import SourceCatalog
from qhawaq.modules.sources.source_citations import SourceCitations

from ..schemas import SourcesAnswer


class SourceStates:
    name = "source_states"
    title = "Where the data comes from and how recent it is"
    description = (
        "Lists every source with its agency, its link, when it was last read and its state: current, late, failing "
        "or waiting. Use it when somebody asks where the data comes from or whether it is up to date."
    )

    def __init__(self, catalog: SourceCatalog, citations: SourceCitations) -> None:
        self.catalog = catalog
        self.citations = citations

    async def answer(self) -> SourcesAnswer:
        cited = await self.citations.cite(*(source.name for source in self.catalog.all()))
        return SourcesAnswer(sources=[CitationResponse.of(report) for report in cited.values()])
