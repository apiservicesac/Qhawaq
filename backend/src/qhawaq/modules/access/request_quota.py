from __future__ import annotations

from dooservice_kernel.config import Config
from dooservice_kernel.network import ClientAddress
from dooservice_kernel.ports import Ports
from dooservice_kernel.throttle import Throttle, TooManyAttemptsError
from fastapi import Request

from .config import AccessConfig
from .errors import QuotaExceededError


class RequestQuota:
    """What a public route depends on, so that no single address wears the server out."""

    @classmethod
    async def count_query(cls, request: Request) -> None:
        cls.admit(request, "queries", cls.settings(request).queries_per_minute)

    @classmethod
    async def count_download(cls, request: Request) -> None:
        cls.admit(request, "downloads", cls.settings(request).downloads_per_minute)

    @classmethod
    def count_assistant_query(cls, request: Request) -> None:
        cls.admit(request, "assistant queries", cls.settings(request).assistant_queries_per_minute)

    @staticmethod
    def settings(request: Request) -> AccessConfig:
        config: Config = request.app.state.config
        return config.section(AccessConfig)

    @staticmethod
    def admit(request: Request, what: str, limit: int) -> None:
        try:
            Ports.of(request.app).get(Throttle).admit(f"{what} {ClientAddress.of(request)}", limit, window=60)
        except TooManyAttemptsError as error:
            raise QuotaExceededError(f"Up to {limit} {what} a minute", {"limit": limit}) from error
