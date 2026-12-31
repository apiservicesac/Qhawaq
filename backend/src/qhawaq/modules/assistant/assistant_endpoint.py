from __future__ import annotations

from contextlib import AsyncExitStack

from dooservice_kernel.errors import DomainError
from dooservice_kernel.problems import ProblemRenderer
from mcp.server.transport_security import TransportSecuritySettings
from starlette.requests import Request
from starlette.types import Receive, Scope, Send

from qhawaq.modules.access.request_quota import RequestQuota

from .assistant_server import AssistantServer


class AssistantEndpoint:
    """The assistant's door in the API. Each request stands alone, with no session to keep."""

    def __init__(self, server: AssistantServer) -> None:
        # What the protections against other pages guard is private data, and here all is public.
        server.streamable_http_app(
            stateless_http=True,
            json_response=True,
            transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
        )
        self.sessions = server.session_manager
        self.running = AsyncExitStack()

    async def start(self) -> None:
        await self.running.enter_async_context(self.sessions.run())

    async def stop(self) -> None:
        await self.running.aclose()

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        try:
            RequestQuota.count_assistant_query(Request(scope))
        except DomainError as error:
            refusal = ProblemRenderer().render(error.status, error.code, error.title, error.detail, error.params)
            await refusal(scope, receive, send)
            return
        await self.sessions.asgi_app(scope, receive, send)
