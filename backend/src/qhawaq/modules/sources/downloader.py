from __future__ import annotations

from collections.abc import Mapping

import httpx2
import msgspec

from .errors import SourceDataError, SourceUnavailableError


class Downloader:
    """The only door to the agencies' servers."""

    USER_AGENT = "Qhawaq (+https://github.com/apiservicesac/Qhawaq)"
    TIMEOUT = httpx2.Timeout(120, connect=20)
    PARTIAL_CONTENT = 206

    def __init__(self, transport: httpx2.AsyncBaseTransport | None = None) -> None:
        self.client = httpx2.AsyncClient(
            headers={"User-Agent": self.USER_AGENT},
            timeout=self.TIMEOUT,
            follow_redirects=True,
            transport=transport,
        )

    async def start(self) -> None:
        """The client opens its connections by itself, on the first request."""

    async def stop(self) -> None:
        await self.client.aclose()

    async def exists(self, url: str) -> bool:
        try:
            response = await self.client.head(url)
        except httpx2.HTTPError as error:
            raise SourceUnavailableError(f"{url}: {error!r}") from error
        if response.status_code == httpx2.codes.NOT_FOUND:
            return False
        self.require_success(response)
        return True

    async def read(self, url: str, parameters: Mapping[str, str] | None = None) -> bytes:
        return (await self.request(url, parameters)).content

    async def read_json[Expected](
        self, url: str, expected: type[Expected], parameters: Mapping[str, str] | None = None
    ) -> Expected:
        content = await self.read(url, parameters)
        try:
            return msgspec.json.decode(content, type=expected)
        except msgspec.DecodeError as error:
            raise SourceDataError(f"{url}: {error}") from error

    async def read_range(self, url: str, byte_range: str) -> bytes:
        response = await self.request(url, headers={"Range": f"bytes={byte_range}"})
        if response.status_code != self.PARTIAL_CONTENT:
            raise SourceDataError(f"{url}: the server ignored the requested range")
        return response.content

    async def request(
        self, url: str, parameters: Mapping[str, str] | None = None, headers: Mapping[str, str] | None = None
    ) -> httpx2.Response:
        try:
            response = await self.client.get(url, params=parameters, headers=headers)
        except httpx2.HTTPError as error:
            raise SourceUnavailableError(f"{url}: {error!r}") from error
        self.require_success(response)
        return response

    def require_success(self, response: httpx2.Response) -> None:
        if not response.is_success:
            raise SourceUnavailableError(f"{response.url}: answered {response.status_code}")
