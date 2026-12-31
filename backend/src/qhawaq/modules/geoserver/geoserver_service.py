from __future__ import annotations

import httpx2

from .config import GeoserverConfig
from .constants import REQUEST_TIMEOUT
from .errors import GeoserverError


class GeoserverService:
    """The administration of a GeoServer, over its REST interface."""

    def __init__(self, config: GeoserverConfig, transport: httpx2.AsyncBaseTransport | None = None) -> None:
        self.client = httpx2.AsyncClient(
            base_url=f"{config.address.rstrip('/')}/rest/",
            auth=(config.user, config.password),
            timeout=REQUEST_TIMEOUT.total_seconds(),
            transport=transport,
        )

    async def close(self) -> None:
        await self.client.aclose()

    async def create(self, path: str, description: dict[str, object]) -> None:
        self.require_success(await self.client.post(path, json=description))

    async def change(self, path: str, description: dict[str, object]) -> None:
        self.require_success(await self.client.put(path, json=description))

    async def create_from_text(self, path: str, content: bytes, content_type: str) -> None:
        self.require_success(await self.client.post(path, content=content, headers={"Content-Type": content_type}))

    async def delete(self, path: str) -> None:
        response = await self.client.delete(path)
        if response.status_code != httpx2.codes.NOT_FOUND:
            self.require_success(response)

    def require_success(self, response: httpx2.Response) -> None:
        if not response.is_success:
            request = response.request
            raise GeoserverError(
                f"{request.method} {request.url.path} answered {response.status_code}: {response.text[:300]}"
            )
