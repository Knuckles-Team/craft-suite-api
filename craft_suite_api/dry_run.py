"""An undocumented dry run is refused, never sent (CONN-CRAFT-SUITE-API-APPS-R025).

An app ignores an argument it does not know, so a dry run its command does not
document would change the document or the file. The call carrying it is refused
before it reaches the app. A documented dry run passes in the spelling the app
documents as a parameter; a mention in prose is not one. While an app loads, the
call is refused and may be repeated. Nothing else about a call is checked here.
"""

from __future__ import annotations

import contextlib
import json
from collections.abc import Iterator, Mapping
from typing import Any

from fastmcp.exceptions import NotFoundError, ToolError
from fastmcp.server.middleware import Middleware, MiddlewareContext

from .app_command_build import UnavailableCommand, command_tool_name
from .app_command_provider import AppCommandProvider
from .app_command_tool import CommandTool
from .app_dispatch import DISPATCH
from .app_signature import documented_spellings, is_dry_run

__all__ = ["DRY_RUN_UNDOCUMENTED", "DryRunGuard"]

DRY_RUN_UNDOCUMENTED = "DRY_RUN_UNDOCUMENTED"


def _opened(value: Any) -> Any:
    """``value``, parsed when it is the JSON text of an object or a list."""
    if isinstance(value, str) and value.lstrip()[:1] in ("{", "["):
        with contextlib.suppress(ValueError):
            return json.loads(value)
    return value


def _requested(value: Any) -> Iterator[str]:
    """Every key at any depth of ``value`` that asks for a dry run."""
    value = _opened(value)
    inner: list[Any] = list(value) if isinstance(value, list | tuple) else []
    if isinstance(value, Mapping):
        yield from (str(key) for key in value if is_dry_run(key))
        inner = [item for key, item in value.items() if not is_dry_run(key)]
    for item in inner:
        yield from _requested(item)


def _documented(tool: Any) -> tuple[str, ...]:
    """The dry-run parameters that the documentation of ``tool`` declares."""
    if tool is None:
        return ()
    if isinstance(tool, CommandTool):
        return tool.dry_run_names
    # An app's own tool puts its signature behind "Params:" in its description.
    _, _, signature = (tool.description or "").partition("Params:")
    return documented_spellings(tool.parameters, signature)


class DryRunGuard(Middleware):
    """Refuses a dry run that the called command does not document."""

    def __init__(self, commands: AppCommandProvider) -> None:
        self._commands = commands

    async def _named(self, server: Any, app: str, command_id: str) -> Any:
        """The command a dispatch call names; ``None`` when the app has no such one."""
        # Asking by name waits for a loading app and answers its stand-in.
        tool = await server.get_tool(command_tool_name(app, command_id, set()))
        if tool is None or isinstance(tool, CommandTool):
            return self._commands.command(app, command_id)
        return tool

    async def _judged(self, server: Any, name: str, arguments: dict[str, Any]) -> Any:
        """The tool whose documentation decides: the command a dispatch call names."""
        for app, dispatch in DISPATCH.items():
            if name in {f"{app}_{own}" for own in dispatch.dispatch_tools}:
                named = (arguments[k] for k in ("id", "command") if arguments.get(k))
                return await self._named(server, app, str(next(named, "")))
        tool = await server.get_tool(name)
        if tool is None:
            raise NotFoundError(f"Unknown tool: {name!r}")
        return tool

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
        if isinstance(tool, UnavailableCommand):
            # Its documentation is not known yet: the retryable refusal is the answer.
            return await tool.run(arguments)
        documented = _documented(tool)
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
