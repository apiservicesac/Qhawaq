from __future__ import annotations

from qhawaq.modules.sources.errors import SourceDataError

from .forecast_variable import ForecastVariable


class GfsIndex:
    """The text beside each GFS file that tells where every variable begins."""

    def __init__(self, content: bytes) -> None:
        self.lines = content.decode().splitlines()

    def byte_range(self, variable: ForecastVariable) -> str:
        """Where the variable is. When rain comes twice, the last one counts from the start of
        the run."""
        positions = [position for position, line in enumerate(self.lines) if f":{variable}:" in line]
        if not positions:
            raise SourceDataError(f"The GFS index does not list {variable}")
        first = self.start_of(positions[-1])
        if positions[-1] + 1 == len(self.lines):
            return f"{first}-"
        return f"{first}-{self.start_of(positions[-1] + 1) - 1}"

    def start_of(self, position: int) -> int:
        return int(self.lines[position].split(":")[1])
