from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
import shutil


class ArchiveStorage:
    """The only door to the archive, a local folder. Everything in it has a name relative to
    that folder and appears there only once it is complete."""

    def __init__(self, directory: Path) -> None:
        self.directory = directory

    def path(self, name: str) -> Path:
        return self.directory / name

    def holds(self, name: str) -> bool:
        return self.path(name).exists()

    def names(self, pattern: str) -> list[str]:
        return sorted(str(path.relative_to(self.directory)) for path in self.directory.glob(pattern))

    def save(self, name: str, write: Callable[[Path], object]) -> None:
        destination = self.path(name)
        destination.parent.mkdir(parents=True, exist_ok=True)
        incomplete = destination.with_name(f"{destination.name}.incomplete")
        if incomplete.is_dir():
            shutil.rmtree(incomplete)
        write(incomplete)
        incomplete.replace(destination)
