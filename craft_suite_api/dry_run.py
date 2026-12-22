"""An undocumented dry run is refused, never sent (CONN-CRAFT-SUITE-API-APPS-R025).

An app ignores an argument it does not know, so a dry run its command does not
document would change the document or the file. The call carrying it is refused
before it reaches the app. A documented dry run passes in the spelling the app
documents. Nothing else about a call is checked here.
"""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping
from typing import Any

from fastmcp.exceptions import ToolError
from fastmcp.server.middleware import Middleware, MiddlewareContext

from .app_command_build import UnavailableCommand, command_tool_name
from .app_command_provider import AppCommandProvider
from .app_command_tool import CommandTool
from .app_dispatch import DISPATCH
from .app_signature import documented_spellings

__all__ = ["DRY_RUN_UNDOCUMENTED", "DryRunGuard"]

DRY_RUN_UNDOCUMENTED = "DRY_RUN_UNDOCUMENTED"


def _asks(key: Any) -> bool:
    """Whether ``key`` is a dry run in any spelling."""
    return "dryrun" in re.sub(r"[^a-z]", "", str(key).casefold())


def _requested(value: Any) -> Iterator[str]:
    """Every key at any depth of ``value`` that asks for a dry run."""
    inner: list[Any] = list(value) if isinstance(value, list | tuple) else []
    if isinstance(value, Mapping):
        yield from (str(key) for key in value if _asks(key))
        inner = [item for key, item in value.items() if not _asks(key)]
    for item in inner:
        yield from _requested(item)


class DryRunGuard(Middleware):
    """Refuses a dry run that the called command does not document."""

    def __init__(self, commands: AppCommandProvider) -> None:
        self._commands = commands

    async def _judged(self, server: Any, name: str, arguments: dict[str, Any]) -> Any:
        """The tool whose documentation decides: the command a dispatch call names."""
        for app, dispatch in DISPATCH.items():
            if name not in {f"{app}_{own}" for own in dispatch.dispatch_tools}:
                continue
            command_id = next(
                (arguments[k] for k in ("id", "command") if arguments.get(k)), ""
            )
            # An app without generated tools serves one tool per command itself.
            command = self._commands.command(app, command_id) or await server.get_tool(
                command_tool_name(app, str(command_id), set())
            )
            # While the app loads, its commands are unknown and the dispatch tool
            # would still run them, so the dispatch tool itself is judged.
            if command is not None and not isinstance(command, UnavailableCommand):
                return command
        return await server.get_tool(name)

    async def on_call_tool(
        self, context: MiddlewareContext[Any], call_next: Any
    ) -> Any:
        name = context.message.name
        arguments = context.message.arguments or {}
        requested = set(_requested(arguments))
        served = context.fastmcp_context
        if not requested or served is None:
            return await call_next(context)
        tool = await self._judged(served.fastmcp, name, arguments)
        # An unknown tool, or an app still loading, refuses the call by itself.
        if tool is None or isinstance(tool, UnavailableCommand):
            return await call_next(context)
        documented = (
            tool.dry_run_names
            if isinstance(tool, CommandTool)
            else documented_spellings([tool.parameters, tool.description])
        )
        if requested <= set(documented):
            return await call_next(context)
        advice = (
            f"It documents {' and '.join(documented)}."
            if documented
            else "It documents no dry run, so the call could change the real thing."
        )
        raise ToolError(
            f"{DRY_RUN_UNDOCUMENTED}: {name} got {', '.join(sorted(requested))} "
            f"and nothing was sent to the app. {advice}"
        )
