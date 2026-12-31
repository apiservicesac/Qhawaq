from __future__ import annotations

from collections.abc import Callable

import httpx2

from qhawaq.modules.sources.downloader import Downloader


class AgencyServer:
    """Stands for the agencies' servers and remembers what was asked."""

    def __init__(self, answer: Callable[[httpx2.Request], httpx2.Response]) -> None:
        self.answer = answer
        self.requests: list[httpx2.Request] = []

    def handle(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return self.answer(request)

    def transport(self) -> httpx2.MockTransport:
        return httpx2.MockTransport(self.handle)

    def downloader(self) -> Downloader:
        return Downloader(self.transport())
