from __future__ import annotations

from .daily_dataset import DailyDataset


class DailyDatasetCatalog:
    def __init__(self) -> None:
        self.datasets: list[DailyDataset] = []

    def register(self, dataset: DailyDataset) -> None:
        self.datasets.append(dataset)
