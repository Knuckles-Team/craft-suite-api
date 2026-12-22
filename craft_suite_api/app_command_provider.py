"""The provider that serves every declared app's registry commands (R017).

``apps`` maps an app name to its listing command line. Every app's registry
loads in its own background task when the server starts; a listing never
waits for it. Each app's tools appear as soon as its own registry has
loaded, and every known session is sent ``tools/list_changed``. A call to a
command of an app still warming waits up to ``wait_s`` for that app alone,
then answers the typed, retryable refusal ``APP_WARMING``; an app whose
registry could not be read refuses ``APP_REGISTRY_UNREADABLE`` and is retried
in the background (CONN-CRAFT-SUITE-API-APPS-R018).
"""

from __future__ import annotations

import asyncio
import logging
import time
from collections.abc import Sequence
from contextlib import asynccontextmanager
from typing import Any

from fastmcp.server.providers import Provider
from fastmcp.tools import Tool

from . import app_warmup
from .app_command_build import _read_registry, _refusal_tool
from .app_command_tool import CommandTool
from .app_dispatch import COMMAND_TOOL_INFIX, DISPATCH
from .app_session_tracker import SessionTracker
from .app_warmup import APP_REGISTRY_UNREADABLE, APP_WARMING, AppWarmup
from .lifecycle import BACKOFF, DEGRADED, WARMING

__all__ = ["AppCommandProvider"]

_logger = logging.getLogger(__name__)

#: How long a call to a warming app waits for that app before refusing.
WARMUP_WAIT_S = 20.0
#: The base delay before a failed registry load is retried (grows linearly).
REGISTRY_RETRY_S = 15.0
#: How many times a failed registry load is retried in the background.
REGISTRY_RETRIES = 3


class AppCommandProvider(Provider):
    """Serves every declared app's registry commands as tools."""

    def __init__(
        self,
        apps: dict[str, Sequence[str]],
        *,
        tracker: SessionTracker | None = None,
        wait_s: float = WARMUP_WAIT_S,
        retry_s: float = REGISTRY_RETRY_S,
        retries: int = REGISTRY_RETRIES,
    ) -> None:
        super().__init__()
        self._apps = {
            app: tuple(cmd)
            for app, cmd in apps.items()
            if app in DISPATCH and DISPATCH[app].generate
        }
        self._tools: dict[str, Tool] = {}
        self._tasks: dict[str, asyncio.Task[None]] = {}
        self.tracker = tracker
        self.wait_s = wait_s
        self.retry_s = retry_s
        self.retries = retries
        self.warmup = AppWarmup(tuple(self._apps))

    @property
    def counts(self) -> dict[str, int]:
        return self.warmup.counts

    async def _load_one(self, app: str) -> None:
        """Load one app's registry, retrying a failure in the background."""
        for attempt in range(self.retries + 1):
            try:
                tools = await _read_registry(app, self._apps[app], DISPATCH[app])
            except (
                Exception
            ) as exc:  # an app failure never blocks the server; the cause is logged
                _logger.warning("%s: %s: %r", APP_REGISTRY_UNREADABLE, app, exc)
                tools = []
            if tools:
                for tool in tools:
                    self._tools[tool.name] = tool
                self.warmup.settle_ok(app, len(tools))
                _logger.info(
                    "app %s ready: %d command tools after %.1f s",
                    app,
                    len(tools),
                    time.monotonic() - self.warmup.started,
                )
                if self.tracker is not None:
                    await self.tracker.notify_tools_changed()
                return
            self.warmup.settle_failed(app, exhausted=attempt >= self.retries)
            if attempt < self.retries:
                await asyncio.sleep(self.retry_s * (attempt + 1))

    def start(self) -> None:
        """Start each app's load once; idempotent."""
        app_warmup.WARMUP = self.warmup
        for app in self._apps:
            if app not in self._tasks:
                self._tasks[app] = asyncio.ensure_future(self._load_one(app))

    @asynccontextmanager
    async def lifespan(self):
        self.start()
        try:
            yield
        finally:
            for task in self._tasks.values():
                task.cancel()

    async def _list_tools(self) -> Sequence[Tool]:
        self.start()
        return list(self._tools.values())

    def command(self, app: str, command_id: Any) -> CommandTool | None:
        """The loaded command tool of ``app`` with the app's own ``command_id``."""
        for tool in self._tools.values():
            if isinstance(tool, CommandTool) and tool.app == app:
                if tool.command_id == command_id:
                    return tool
        return None

    def _app_of(self, name: str) -> str | None:
        for app in self._apps:
            if name.startswith(f"{app}_{COMMAND_TOOL_INFIX}_"):
                return app
        return None

    async def _get_tool(self, name: str, version: Any = None) -> Tool | None:
        app = self._app_of(name)
        if app is None:
            return None
        self.start()
        tool = self._tools.get(name)
        if tool is not None:
            return tool
        state = await self.warmup.wait(app, self.wait_s)
        tool = self._tools.get(name)
        if tool is not None:
            return tool
        if state == WARMING:
            code, retry_after = APP_WARMING, self.retry_s / 3 or 1.0
        elif state in (DEGRADED, BACKOFF):
            code, retry_after = APP_REGISTRY_UNREADABLE, self.retry_s
        else:
            return None
        return _refusal_tool(name, app, code, retry_after_s=retry_after)
