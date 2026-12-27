"""The provider that serves the engine commands of the declared apps (R017).

The commands come from the catalog that the package ships, so every one of them is
listed from the first moment and stays listed when its app does not run. A call goes
to the dispatch tool of the app; the SDK waits for an app that still starts and
answers with the state of one that does not run (CONN-CRAFT-SUITE-API-APPS-R018).
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import Any

from fastmcp.server.providers import Provider
from fastmcp.tools import Tool

from .app_command_build import catalog_command_tools
from .app_command_tool import CommandTool

__all__ = ["AppCommandProvider"]


class AppCommandProvider(Provider):
    """Serves the commands of ``apps`` as tools."""

    def __init__(self, apps: Iterable[str]) -> None:
        super().__init__()
        self._tools: dict[str, CommandTool] = {}
        self._by_command: dict[tuple[str, str], CommandTool] = {}
        for app in apps:
            self.serve(catalog_command_tools(app).values())

    def serve(self, tools: Iterable[CommandTool]) -> None:
        """Add ``tools`` to what the provider serves."""
        for tool in tools:
            self._tools[tool.name] = tool
            self._by_command[tool.app, tool.command_id] = tool

    def command(self, app: str, command_id: str) -> CommandTool | None:
        """The tool of ``app`` with the app's own ``command_id``."""
        return self._by_command.get((app, command_id))

    def stated_tools(self) -> Mapping[str, Tool]:
        """Every command by its served name, for the agent groups of the SDK."""
        return self._tools

    async def _list_tools(self) -> Sequence[Tool]:
        return list(self._tools.values())

    async def _get_tool(self, name: str, version: Any = None) -> Tool | None:
        return self._tools.get(name)
