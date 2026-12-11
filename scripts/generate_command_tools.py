#!/usr/bin/env python
"""Declare the app command tools the packaged prompts name (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012).

The ``<app>_cmd_<command>`` tools exist only at runtime: each app engine keeps
a command registry and ``craft_suite_api.app_command_build`` serves one tool per
command. The connector-surface standard needs a declared schema for every
tool a prompt names, so this script reads each app's registry, keeps the
commands the prompts name and writes them as literal ``UpstreamTool`` calls
between the markers in ``craft_suite_api/connector_contracts.py`` (the static
gate reads that one module).

Modes:
  --write   read the registries of the app CLIs on PATH and rewrite the block
  --check   compare the block with the registries (needs the app CLIs)
"""

from __future__ import annotations

import argparse
import ast
import asyncio
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS = ROOT / "craft_suite_api" / "connector_contracts.py"
PROMPTS = ROOT / "craft_suite_api" / "prompts"
BLOCKS = ("contracts", "links", "upstream tools")
NAMED = re.compile(r"\b([a-z][a-z0-9]*)_cmd_[A-Za-z0-9_]+")


def named_tools() -> dict[str, set[str]]:
    """The command tool names the prompts mention, per app."""
    found: dict[str, set[str]] = {}
    for path in sorted(PROMPTS.glob("*.json")):
        text = path.read_text(encoding="utf-8")
        for match in NAMED.finditer(text):
            found.setdefault(match.group(1), set()).add(match.group(0))
    return found


async def registry(app: str) -> dict[str, tuple[str, dict[str, Any], bool]]:
    """Served name -> (description, input schema, destructive) from the app's live registry."""
    from fastmcp import Client
    from fastmcp.client.transports import StdioTransport

    from craft_suite_api import app_command_build
    from craft_suite_api.app_dispatch import DISPATCH
    from craft_suite_api.upstreams import UPSTREAMS

    decl = next(d for d in UPSTREAMS if d.name == app)
    dispatch = DISPATCH[app]
    if dispatch.generate:
        tools = await app_command_build._read_registry(
            app, (decl.command, *decl.args), dispatch
        )
        return {
            t.name: (
                t.description or "",
                dict(t.parameters),
                not (t.annotations and t.annotations.read_only_hint),
            )
            for t in tools
        }
    # An app whose own MCP serves one tool per command: its tools, namespaced.
    transport = StdioTransport(decl.command, list(decl.args))
    async with Client(transport, timeout=app_command_build.LIST_TIMEOUT_S) as client:
        listed = await client.list_tools()
    return {
        f"{app}_{t.name}": (
            t.description or "",
            dict(t.input_schema),
            bool(t.annotations and t.annotations.destructive_hint),
        )
        for t in listed
    }


def _literal(value: Any) -> Any:
    """JSON-literal only: keys sorted, no non-literal values."""
    return json.loads(json.dumps(value, sort_keys=True))


async def collect() -> list[tuple[str, str, str, dict[str, Any], bool]]:
    rows = []
    for app, names in sorted(named_tools().items()):
        live = await registry(app)
        for name in sorted(names):
            if name not in live:
                raise SystemExit(
                    f"{name}: named by a prompt, absent from the {app} registry"
                )
            description, schema, destructive = live[name]
            rows.append(
                (app, name[len(app) + 1 :], description, _literal(schema), destructive)
            )
    return rows


def _marker(kind: str, which: str) -> str:
    return (
        f"    # {which} generated command {kind} (scripts/generate_command_tools.py)\n"
    )


TASK = "app-commands"
#: The one prompt every command tool is linked to. The composed pack ontology
#: must stay under the engine's 2 MiB cap and each (prompt, tool) pair costs
#: a triple, so the specialist prompts that also name a tool are not linked
#: one by one; the operator prompt names them all.
LINK_PROMPT = "craft-suite-operator"


def render(rows: list[tuple[str, str, str, dict[str, Any], bool]]) -> dict[str, str]:
    """The three generated blocks: one contract, one link per app, and the declared tools."""
    by_app: dict[str, list[str]] = {}
    for app, tool, *_ in rows:
        by_app.setdefault(app, []).append(f"{app}_{tool}")
    steps = "".join(
        f"ToolStep({n!r}, params=(), result=('result',)),\n"
        for names in by_app.values()
        for n in names
    )
    contracts = [
        f"ToolUseContract({TASK!r}, ({steps}), "
        "'Run the app command tools the prompts name.'),\n"
    ]
    links = [
        f"SurfaceLink({TASK!r}, tools={tuple(names)!r}, "
        f"prompts=({LINK_PROMPT!r},), skills=()),\n"
        for names in by_app.values()
    ]
    tools = [
        f"UpstreamTool({app!r}, {tool!r}, {description!r}, {schema!r}, {destructive!r}),\n"
        for app, tool, description, schema, destructive in rows
    ]
    return {
        kind: _marker(kind, "BEGIN") + "".join(parts) + _marker(kind, "END")
        for kind, parts in zip(BLOCKS, (contracts, links, tools), strict=True)
    }


def _span(text: str, kind: str) -> tuple[int, int]:
    begin, end = _marker(kind, "BEGIN"), _marker(kind, "END")
    start, stop = text.find(begin), text.find(end)
    if start < 0 or stop < 0:
        raise SystemExit(
            f"the generated {kind} markers are missing from connector_contracts.py"
        )
    return start, stop + len(end)


def _canon(source: str) -> list[str]:
    """The block as parsed calls, so ruff formatting does not matter."""
    tree = ast.parse("(\n" + source + "\n)")
    return [ast.dump(node) for node in ast.walk(tree) if isinstance(node, ast.Call)]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    rendered = render(asyncio.run(collect()))
    text = CONTRACTS.read_text(encoding="utf-8")
    drift = False
    for kind in BLOCKS:
        start, end = _span(text, kind)
        if args.write:
            text = text[:start] + rendered[kind] + text[end:]
        else:
            drift |= _canon(text[start:end]) != _canon(rendered[kind])
    if args.write:
        CONTRACTS.write_text(text, encoding="utf-8")
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main())
