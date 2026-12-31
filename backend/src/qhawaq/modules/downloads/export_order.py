from __future__ import annotations

from datetime import date
from pathlib import Path

import msgspec

from .dataset import Dataset
from .file_format import FileFormat


class ExportOrder(msgspec.Struct, frozen=True):
    """`zone` is a shape in WKB, or nothing for the whole country."""

    dataset: Dataset
    files: list[tuple[date, Path]]
    zone: bytes | None
    file_format: FileFormat
    destination: Path
