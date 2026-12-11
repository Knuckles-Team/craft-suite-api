"""The listing transforms of the apps' own tools (CONN-CRAFT-SUITE-API-APPS-R020).

``ExchangeOutputPaths`` wraps an app's own exchange tool so only real output
paths move into the run; ``HideDispatchTools`` drops the apps' single-command
dispatch tools from listings only.
"""

from __future__ import annotations

import functools
from collections.abc import Sequence
from typing import Any

from fastmcp.server.transforms import Transform
from fastmcp.tools import Tool, ToolResult

from .app_output_paths import ROOT_RELATIVE_APPS, output_path_args, root_relative

__all__ = ["ExchangeOutputPaths", "HideDispatchTools"]


@functools.cache
def _output_paths_tool_class() -> Any:
    from fastmcp.server.providers.proxy import ProxyTool
    from scion_sdk.mcp.upstreams.exchange import ExchangeProxyTool

    class RootRelativeProxyTool(ProxyTool):
        """Hands a root-relative app the exchange's paths relative to its roots."""

        async def run(self, arguments: dict[str, Any], context: Any = None) -> Any:
            decl = getattr(self, "_exchange_decl", None)
            runtime = getattr(self, "_exchange_runtime", None)
            if decl is not None and runtime is not None:
                if decl.name in ROOT_RELATIVE_APPS:
                    arguments = root_relative(dict(arguments or {}), runtime)
            return await super().run(arguments, context)

    class OutputPathsProxyTool(ExchangeProxyTool, RootRelativeProxyTool):
        """An app's own tool whose exchange moves only real output paths.

        Its method order puts ``RootRelativeProxyTool`` between the SDK's
        forwarding tool and the proxy, so the prepared arguments are made
        root-relative right before the call reaches the app.
        """

        _call_path_args: tuple[str, ...] = ()

        def _spec(self) -> Any:
            import dataclasses

            return dataclasses.replace(super()._spec(), path_args=self._call_path_args)

        async def run(
            self, arguments: dict[str, Any], context: Any = None
        ) -> ToolResult:
            self._call_path_args = output_path_args(dict(arguments or {}))
            return await super().run(arguments, context)

    return OutputPathsProxyTool


class ExchangeOutputPaths(Transform):
    """The apps' own tools move only real output paths into the run.

    The SDK exchange moves every relative ``path`` value into the run folder,
    which breaks app tools whose ``path`` is not a file: effectcraft's
    ``get_property``/``set_property``/``add_keyframe`` take a property path
    such as ``transform/opacity``. Each call keeps the same rule the command
    tools use (``output_path_args``) (CONN-CRAFT-SUITE-API-APPS-R020).
    """

    async def get_tool(self, name: str, call_next: Any, *, version: Any = None) -> Any:
        tool = await call_next(name, version=version)
        from scion_sdk.mcp.upstreams.exchange import ExchangeProxyTool

        wrapper = _output_paths_tool_class()
        if isinstance(tool, ExchangeProxyTool) and not isinstance(tool, wrapper):
            wrapped = wrapper.bind(tool, tool._exchange_decl, tool._exchange_runtime)
            # The namespace transform renamed the tool; calls keep the app's name.
            wrapped._backend_name = tool._backend_name or tool.name
            return wrapped
        return tool


class HideDispatchTools(Transform):
    """Drops the apps' single-command dispatch tools from listings only.

    The generated command tools route through them, so a call by name still
    resolves; a client lists one tool per command, never the router.
    """

    def __init__(self, names: Sequence[str]) -> None:
        self._names = frozenset(names)

    async def list_tools(self, tools: Sequence[Tool]) -> Sequence[Tool]:
        return [tool for tool in tools if tool.name not in self._names]
