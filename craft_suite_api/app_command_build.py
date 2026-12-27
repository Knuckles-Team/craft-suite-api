"""Building the command tools of an app from its catalog (R017).

``build_command_tools`` turns registry entries into ``CommandTool`` objects;
``catalog_command_tools`` does it for the entries that the package ships.
"""

from __future__ import annotations

import functools
import hashlib
import re
from collections.abc import Sequence
from typing import Any

from scion_sdk.tool_labels import CALLER_ANSWERS
from scion_sdk.upstream_wire import UPSTREAM_META_KEY, UPSTREAM_META_NAMESPACE_KEY

from .app_catalog import app_catalog
from .app_command_tool import CommandTool
from .app_dispatch import COMMAND_TOOL_INFIX, DISPATCH, Dispatch
from .app_dry_run_names import documented_spellings
from .app_param_fragments import typed_properties

__all__ = [
    "MAX_NAME",
    "build_command_tools",
    "catalog_command_tools",
    "command_tool_name",
]

#: The longest tool name served; longer names keep a stable hash suffix.
MAX_NAME = 64
#: The longest description served; the app's own docs are cut past it.
MAX_DESCRIPTION = 1000
#: A context argument's own description is cut past this many characters.
MAX_CONTEXT_DESCRIPTION = 120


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


def _without_answers(schema: dict[str, Any]) -> dict[str, Any]:
    """``schema`` without an argument that confirms the call.

    The caller can be an agent, so no argument of it answers for a person.
    """
    for name in CALLER_ANSWERS & set(schema["properties"]):
        schema["properties"].pop(name)
        if name in schema.get("required", ()):
            schema["required"].remove(name)
    return schema


def build_command_tools(
    app: str,
    dispatch: Dispatch,
    *,
    entries: Sequence[dict[str, Any]],
    run_schema: Any,
) -> list[CommandTool]:
    """One tool per registry entry of ``app``."""
    run_props = dict((run_schema or {}).get("properties") or {})
    context = {
        key: spec
        for key, spec in run_props.items()
        if key not in (dispatch.id_arg, dispatch.params_arg)
    }
    taken: set[str] = set()
    tools: list[CommandTool] = []
    for entry in entries:
        schema = _without_answers(_schema(entry, context))
        own = set(schema["properties"]) - set(context)
        tools.append(
            CommandTool(
                name=command_tool_name(app, entry["id"], taken),
                description=_description(app, entry),
                parameters=schema,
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


@functools.cache
def catalog_command_tools(app: str) -> dict[str, CommandTool]:
    """Every command of ``app`` that the package ships, by its served name."""
    dispatch = DISPATCH[app]
    if not dispatch.generate or dispatch.run_tool is None:
        return {}
    catalog = app_catalog(app)
    tools = build_command_tools(
        app,
        dispatch,
        entries=catalog.commands,
        run_schema=catalog.tool(dispatch.run_tool).input_schema,
    )
    return {tool.name: tool for tool in tools}
