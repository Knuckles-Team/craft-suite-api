"""Building the command tools and reading one app's registry (R017).

``build_command_tools`` turns one app's registry entries into ``CommandTool``
objects; ``_read_registry`` lists one app's registry over a short-lived stdio
child (no file roots) and builds its tools. ``_refusal_tool`` is the stand-in
a warming or unreadable app serves until its registry lands (R018).
"""

from __future__ import annotations

import hashlib
import logging
import os
import re
import shutil
from collections.abc import Sequence
from typing import Any

from fastmcp.tools import Tool, ToolResult
from scion_sdk.upstream_wire import UPSTREAM_META_KEY, UPSTREAM_META_NAMESPACE_KEY

from .app_call_class import class_annotations
from .app_command_tool import CommandTool
from .app_dispatch import COMMAND_TOOL_INFIX, Dispatch
from .app_param_fragments import typed_properties
from .app_registry import parse_registry
from .app_signature import documented_spellings
from .app_warmup import APP_REGISTRY_UNREADABLE, APP_WARMING
from .command_classes import declared, unclassified

__all__ = [
    "COMMAND_UNCLASSIFIED",
    "LIST_TIMEOUT_S",
    "MAX_NAME",
    "build_command_tools",
    "command_tool_name",
]

_logger = logging.getLogger(__name__)

#: Logged with the commands of an app that the class table does not name yet.
COMMAND_UNCLASSIFIED = "COMMAND_UNCLASSIFIED"
#: The longest tool name served; longer names keep a stable hash suffix.
MAX_NAME = 64
#: The longest description served; the app's own docs are cut past it.
MAX_DESCRIPTION = 1000
#: A context argument's own description is cut past this many characters.
MAX_CONTEXT_DESCRIPTION = 120
LIST_TIMEOUT_S = 90.0


def command_tool_name(app: str, command_id: str, taken: set[str]) -> str:
    """``<app>_cmd_<id>`` with non-name characters as ``_``; unique and bounded."""
    slug = re.sub(r"[^A-Za-z0-9_]+", "_", command_id).strip("_") or "command"
    name = f"{app}_{COMMAND_TOOL_INFIX}_{slug}"
    digest = hashlib.sha256(command_id.encode()).hexdigest()[:8]
    if len(name) > MAX_NAME:
        name = f"{name[: MAX_NAME - 9]}_{digest}"
    if name in taken:
        name = f"{name[: MAX_NAME - 9]}_{digest}"
    taken.add(name)
    return name


def _menu_text(entry: dict[str, Any]) -> Any:
    menu = entry.get("menu") or entry.get("location") or entry.get("panel")
    if isinstance(menu, list):
        menu = " > ".join(str(m) for m in menu)
    return menu


def _description(app: str, entry: dict[str, Any]) -> str:
    label = str(entry.get("label") or entry["id"])
    parts = [f"{app}: {label} (command `{entry['id']}`)."]
    params = entry.get("params")
    if isinstance(params, str) and params:
        parts.append(f"Params: {params}")
    menu = _menu_text(entry)
    if menu:
        parts.append(f"Menu: {menu}.")
    if entry.get("needsDocument"):
        parts.append("Needs an open document.")
    text = " ".join(parts)
    return text if len(text) <= MAX_DESCRIPTION else text[: MAX_DESCRIPTION - 1] + "…"


def _context_spec(spec: Any) -> dict[str, Any]:
    """A dispatch context argument, trimmed: its type and a short description."""
    if not isinstance(spec, dict):
        return {}
    out = {k: spec[k] for k in ("type", "anyOf", "minimum") if k in spec}
    description = str(spec.get("description") or "")
    if description:
        out["description"] = description[:MAX_CONTEXT_DESCRIPTION]
    return out


def _schema(entry: dict[str, Any], context: dict[str, Any]) -> dict[str, Any]:
    schema = entry.get("schema")
    params = entry.get("params")
    if not (isinstance(schema, dict) and schema.get("type") == "object"):
        # pdfcraft publishes its JSON schema in ``params`` itself.
        schema = params if isinstance(params, dict) else None
    if isinstance(schema, dict) and schema.get("type") == "object":
        props = dict(schema.get("properties") or {})
        required = list(schema.get("required") or [])
    else:
        # Typed where the prose reads without doubt, open otherwise; the
        # fragment's documentation stays once, in the description's Params.
        props = typed_properties(params)
        required = []
    for key, spec in context.items():
        props.setdefault(key, _context_spec(spec))
    out: dict[str, Any] = {
        "type": "object",
        "properties": props,
        "additionalProperties": True,
    }
    if required:
        out["required"] = required
    return out


def _name_unclassified(app: str, entries: Sequence[dict[str, Any]]) -> None:
    """Log the commands the class table does not name; they are destructive."""
    unknown = unclassified(app, (entry["id"] for entry in entries))
    if unknown:
        _logger.warning(
            "%s: %s has commands without a class, each call needs an approval: %s",
            COMMAND_UNCLASSIFIED,
            app,
            ", ".join(unknown),
        )


def build_command_tools(
    app: str,
    dispatch: Dispatch,
    *,
    entries: Sequence[dict[str, Any]],
    run_schema: Any,
) -> list[Tool]:
    """One tool per registry entry of ``app``."""
    run_props = dict((run_schema or {}).get("properties") or {})
    context = {
        key: spec
        for key, spec in run_props.items()
        if key not in (dispatch.id_arg, dispatch.params_arg)
    }
    _name_unclassified(app, entries)
    taken: set[str] = set()
    tools: list[Tool] = []
    for entry in entries:
        schema = _schema(entry, context)
        own = set(schema["properties"]) - set(context)
        tools.append(
            CommandTool(
                name=command_tool_name(app, entry["id"], taken),
                description=_description(app, entry),
                parameters=schema,
                annotations=class_annotations(declared(app, entry["id"])),
                title=str(entry.get("label") or entry["id"])[:80],
                tags={f"ns:{app}"},
                # The same group metadata the SDK stamps on the app's own tools,
                # so a gateway loads and unloads them with their app.
                meta={
                    UPSTREAM_META_KEY: {
                        UPSTREAM_META_NAMESPACE_KEY: app,
                        "upstream": app,
                    }
                },
                command_id=entry["id"],
                dispatch_name=f"{app}_{dispatch.run_tool}",
                id_arg=dispatch.id_arg,
                params_arg=dispatch.params_arg,
                context_args=tuple(k for k in context if k not in own),
                app=app,
                dry_run_names=documented_spellings(
                    entry.get("schema"), entry.get("params")
                ),
            )
        )
    return tools


async def _read_registry(
    app: str, command: Sequence[str], dispatch: Dispatch
) -> list[Tool]:
    """List one app's registry over a short-lived stdio child (no file roots)."""
    from fastmcp import Client
    from fastmcp.client.transports import StdioTransport

    binary = shutil.which(command[0])
    if binary is None:
        _logger.warning("%s: %s (binary not found)", APP_REGISTRY_UNREADABLE, app)
        return []
    transport = StdioTransport(binary, list(command[1:]), env=os.environ.copy())
    async with Client(transport, timeout=LIST_TIMEOUT_S) as client:
        listed = {tool.name: tool for tool in await client.list_tools()}
        run = listed.get(dispatch.run_tool)
        if dispatch.list_tool not in listed or run is None:
            _logger.warning("%s: %s (no registry tools)", APP_REGISTRY_UNREADABLE, app)
            return []
        result = await client.call_tool(
            dispatch.list_tool, dict(dispatch.list_args), raise_on_error=False
        )
    text = "".join(getattr(block, "text", "") for block in result.content)
    entries = parse_registry(text, result.structured_content)
    if not entries:
        _logger.warning("%s: %s (empty listing)", APP_REGISTRY_UNREADABLE, app)
        return []
    return build_command_tools(
        app, dispatch, entries=entries, run_schema=run.input_schema
    )


class UnavailableCommand(Tool):
    """A command whose app cannot serve it yet; every call to it is refused."""


def _refusal_tool(name: str, app: str, code: str, *, retry_after_s: float) -> Tool:
    """A stand-in for a command tool whose app cannot serve it yet."""

    class _Refusal(UnavailableCommand):
        async def run(self, arguments: dict[str, Any]) -> ToolResult:
            payload = {
                "refused": True,
                "code": code,
                "app": app,
                "tool": name,
                "retryable": True,
                "retry_after_s": retry_after_s,
            }
            text = (
                f"{code}: {app} is still loading its command registry; "
                f"retry after {retry_after_s:g} s"
                if code == APP_WARMING
                else f"{code}: {app}'s command registry could not be read; "
                f"it is retried in the background, retry after {retry_after_s:g} s"
            )
            return ToolResult(content=text, structured_content=payload, is_error=True)

    return _Refusal(
        name=name,
        description=f"{app} command (refused: {code})",
        parameters={"type": "object", "additionalProperties": True},
        tags={f"ns:{app}"},
    )
