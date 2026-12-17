"""A call to an app's command router has the effect of the command inside it.

The router tools (``execute``, ``command_run``, ``command_batch``, ``batch``,
``anicraft_run``) are hidden from listings but still resolve by name, so a call
through one could send, save over a file or run a script without the
destructive declaration the per-command tool carries. This guard resolves the
command ids in the call before anything runs: a command the generated tables
know and that only edits the working copy runs freely, a send, a save or export,
a script or command line waits for approval, and a command no table names counts
as destructive (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R084).
"""

from __future__ import annotations

import contextvars
import importlib
import pkgutil
import re
from typing import Any

from fastmcp.server.middleware import Middleware
from fastmcp.tools import ToolResult
from scion_sdk.mcp.dispatch_effect import DispatchEffect, dispatch_effect, guard_dispatch

from . import app_dispatch
from .app_dispatch import DISPATCH
from .approval import approval_effect

__all__ = ["GuardCommandRouters", "classify_command", "router_calls", "routed_by_command_tool"]

#: Set while a generated command tool forwards to its own router.
routed_by_command_tool: contextvars.ContextVar[bool] = contextvars.ContextVar(
    "routed_by_command_tool", default=False
)

#: Routers that run several commands in one call, with the argument naming them.
_BATCH_ROUTERS = ("command_batch", "batch")
_COMMAND = re.compile(r"\(command `([^`]+)`\)")
_EFFECT_ID = re.compile(
    r"(?:^|[._-])(?:save|saveas|export|send|script|render|publish|overwrite|"
    r"commandline|command_line|run_script|exec)", re.IGNORECASE
)


def _known() -> dict[str, set[str]]:
    """Per app, the command ids the generated tables name."""
    from .surface.upstream import generated

    known: dict[str, set[str]] = {}
    for info in pkgutil.iter_modules(generated.__path__):
        module = importlib.import_module(f"{generated.__name__}.{info.name}")
        for tool in getattr(module, "UPSTREAM_TOOLS", ()):
            match = _COMMAND.search(tool.description)
            if match:
                known.setdefault(tool.upstream, set()).add(match.group(1))
    return known


_KNOWN: dict[str, set[str]] | None = None


def classify_command(app: str, command_id: Any) -> DispatchEffect | None:
    """The effect of one command id; ``None`` when no table names it."""
    global _KNOWN
    if _KNOWN is None:
        _KNOWN = _known()
    if not isinstance(command_id, str) or command_id not in _KNOWN.get(app, ()):
        return None
    slug = re.sub(r"[^A-Za-z0-9_]+", "_", command_id).strip("_")
    served = f"{app}_{app_dispatch.COMMAND_TOOL_INFIX}_{slug}"
    if approval_effect(served) or _EFFECT_ID.search(command_id):
        return DispatchEffect.DESTRUCTIVE
    return DispatchEffect.WRITE


def _router(name: str) -> tuple[str, str, str] | None:
    """``(app, kind, id_arg)`` for a served router name, else ``None``."""
    for app, dispatch in DISPATCH.items():
        for tool in dispatch.dispatch_tools:
            if name == f"{app}_{tool}":
                return app, "run", dispatch.id_arg
        for tool in _BATCH_ROUTERS:
            if name == f"{app}_{tool}":
                return app, "batch", dispatch.id_arg
    return None


def router_calls(name: str, arguments: dict[str, Any]) -> list[tuple[str, Any]] | None:
    """``(app, command id)`` for each command a router call holds; ``None`` when
    ``name`` is not a router."""
    found = _router(name)
    if found is None:
        return None
    app, kind, id_arg = found
    if kind == "run":
        return [(app, arguments.get(id_arg))]
    steps = arguments.get("steps") or arguments.get("commands")
    if not isinstance(steps, list):
        return []
    ids = []
    for step in steps:
        step = step if isinstance(step, dict) else {}
        ids.append((app, step.get("id") or step.get("command")))
    return ids


class GuardCommandRouters(Middleware):
    """Asks for approval before a router call that holds a destructive or unnamed command."""

    async def on_call_tool(self, context: Any, call_next: Any) -> Any:
        message = context.message
        arguments = dict(message.arguments or {})
        calls = router_calls(message.name, arguments)
        if calls is None or routed_by_command_tool.get():
            return await call_next(context)
        refused = await guard_dispatch(
            context.fastmcp_context,
            message.name,
            calls,
            lambda call: classify_command(*call),
            {k: v for k, v in arguments.items() if k != "confirm"},
            confirm=arguments.get("confirm") is True,
        )
        if refused is not None:
            return ToolResult(structured_content=refused) if isinstance(refused, dict) else refused
        return await call_next(context)


def dispatch_effect_of(name: str, arguments: dict[str, Any]) -> DispatchEffect | None:
    """The resolved effect of a router call, or ``None`` when ``name`` is no router."""
    calls = router_calls(name, arguments)
    if calls is None:
        return None
    return dispatch_effect(calls, lambda call: classify_command(*call))
