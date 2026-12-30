from __future__ import annotations

import msgspec

from qhawaq.modules.sources.errors import SourceDataError


class BoundaryResource(msgspec.Struct, frozen=True):
    name: str
    url: str


class BoundaryDataset(msgspec.Struct, frozen=True):
    resources: list[BoundaryResource]


class BoundaryPackage(msgspec.Struct, frozen=True):
    """What the Humanitarian Data Exchange answers about the dataset."""

    result: BoundaryDataset

    def address_of(self, name: str) -> str:
        for resource in self.result.resources:
            if resource.name == name:
                return resource.url
        raise SourceDataError(f"The dataset no longer brings {name}")
