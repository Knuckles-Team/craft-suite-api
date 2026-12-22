"""The class hints of the apps' own tools (CONN-CRAFT-SUITE-API-APPS-R026)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from fastmcp.server.transforms import Transform
from fastmcp.tools import Tool

from .app_call_class import class_annotations
from .app_dispatch import COMMAND_TOOL_INFIX, DISPATCH
from .command_classes import TOOLS, declared
from .upstreams import NAMESPACES

__all__ = ["ClassedAppTools"]


class ClassedAppTools(Transform):
    """Gives each app's own tool the hints of its class in the class table.

    An app marks few of its tools, and what it marks says that the document is
    unchanged, not that no file is written. A tool the table does not name is
    destructive.
    """

    def __init__(self, apps: Sequence[str]) -> None:
        self._apps = {NAMESPACES.get(app, app): app for app in apps}

    def _classed(self, tool: Tool) -> Tool:
        namespace, _, name = tool.name.partition("_")
        app = self._apps.get(namespace)
        if app is None:
            return tool
        if DISPATCH[app].generate and name.startswith(f"{COMMAND_TOOL_INFIX}_"):
            return tool
        hints = class_annotations(declared(app, name, TOOLS))
        return tool.model_copy(update={"annotations": hints})

    async def list_tools(self, tools: Sequence[Tool]) -> Sequence[Tool]:
        return [self._classed(tool) for tool in tools]

    async def get_tool(self, name: str, call_next: Any, *, version: Any = None) -> Any:
        tool = await call_next(name, version=version)
        return None if tool is None else self._classed(tool)
