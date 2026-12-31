from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from dooservice_kernel.errors import DomainError
from mcp.server.mcpserver import Context, MCPServer
from mcp.server.mcpserver.exceptions import ToolError, UnexpectedToolError
from mcp.types import CallToolResult, InputRequiredResult, ToolAnnotations

from .constants import INSTRUCTIONS, SERVER_NAME, SERVER_TITLE
from .tool import AssistantTool


class AssistantServer(MCPServer[Any]):
    """What an assistant sees: tools that only read, and how to answer with them."""

    def __init__(self, tools: Sequence[AssistantTool]) -> None:
        super().__init__(SERVER_NAME, title=SERVER_TITLE, instructions=INSTRUCTIONS, log_level=None)
        reads = ToolAnnotations(
            read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False
        )
        for tool in tools:
            self.add_tool(
                tool.answer, name=tool.name, title=tool.title, description=tool.description, annotations=reads
            )

    async def call_tool(
        self, name: str, arguments: dict[str, Any], context: Context[Any, Any] | None = None
    ) -> CallToolResult | InputRequiredResult:
        """Our own errors reach the assistant with their reason, for it to correct what it asked."""
        try:
            return await super().call_tool(name, arguments, context)
        except UnexpectedToolError as error:
            if isinstance(error.__cause__, DomainError):
                raise ToolError(error.__cause__.detail) from error.__cause__
            raise
