from __future__ import annotations

import asyncio
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from functools import partial

from .constants import PARSING_TASKS_PER_WORKER, PARSING_WORKERS
from .errors import SourceDataError


class ParsingProcess:
    """Runs heavy parsing outside the process that answers the API, so it never waits."""

    def __init__(self) -> None:
        self.executor = self.new_executor()

    def new_executor(self) -> ProcessPoolExecutor:
        return ProcessPoolExecutor(PARSING_WORKERS, max_tasks_per_child=PARSING_TASKS_PER_WORKER)

    async def start(self) -> None:
        """The workers start by themselves, with the first task."""

    async def stop(self) -> None:
        self.executor.shutdown(wait=False, cancel_futures=True)

    async def run[**Arguments, Result](
        self, work: Callable[Arguments, Result], *arguments: Arguments.args, **options: Arguments.kwargs
    ) -> Result:
        executor = self.executor
        try:
            return await asyncio.get_running_loop().run_in_executor(executor, partial(work, *arguments, **options))
        except BrokenProcessPool as error:
            if self.executor is executor:
                self.executor = self.new_executor()
            raise SourceDataError("The parsing process stopped before it finished") from error
