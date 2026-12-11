"""Announcing a tool-list change to every client that can hear it (R018).

fastmcp sends ``notifications/tools/list_changed`` only inside a request.
An app whose registry lands later publishes ``ToolsListChanged`` on the
server's change bus, which every ``subscriptions/listen`` stream
(2026-07-28 clients, the fleet's sync runner) receives, and notifies each
handshake-era session the server has seen on its standalone stream.
"""

from __future__ import annotations

import contextlib
import weakref
from typing import Any

from fastmcp.server.middleware import Middleware
from mcp_types.version import MODERN_PROTOCOL_VERSIONS

__all__ = ["SessionTracker"]


class SessionTracker(Middleware):
    """Announces a tool-list change to every client that can hear it."""

    def __init__(self, server: Any = None) -> None:
        self.server = server
        self.sessions: weakref.WeakSet[Any] = weakref.WeakSet()

    async def on_message(self, context, call_next):  # fastmcp hook
        ctx = context.fastmcp_context
        if ctx is not None:
            with contextlib.suppress(Exception):
                # ``ctx.session`` is a per-request proxy; a handshake-era
                # connection behind it lives as long as the client's session.
                connection = getattr(ctx.session, "_connection", None)
                version = getattr(connection, "protocol_version", None)
                if connection is not None and version not in MODERN_PROTOCOL_VERSIONS:
                    self.sessions.add(connection)
        return await call_next(context)

    async def notify_tools_changed(self) -> int:
        """Publish the change; returns how many channels it went out on."""
        sent = 0
        if self.server is not None:
            from mcp.server.subscriptions import ToolsListChanged
            from scion_sdk.mcp.change_events import change_bus

            with contextlib.suppress(LookupError):
                await change_bus(self.server).publish(ToolsListChanged())
                sent += 1
        for session in list(self.sessions):
            try:
                await session.send_tool_list_changed()
                sent += 1
            except Exception:  # a closed session is dropped, never raised
                self.sessions.discard(session)
        return sent
