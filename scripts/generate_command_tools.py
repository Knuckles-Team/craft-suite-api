#!/usr/bin/env python
"""Declare the app command tools the packaged prompts name (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012).

The ``<app>_cmd_<command>`` tools exist only at runtime: each app engine keeps
a command registry and ``craft_suite_api.app_command_build`` serves one tool per
command. The connector-surface standard needs a declared schema for every tool
a prompt names, so this script reads each app's registry, keeps the commands
the prompts name and writes them as whole generated modules that the connector
surface re-exports:

  craft_suite_api/surface/commands.py         the one command contract, one link per app
  craft_suite_api/surface/upstream/generated/  one module of declared tools per app

Modes:
  --write   read the registries of the app CLIs on PATH and rewrite the modules
  --check   compare the modules with the registries (needs the app CLIs)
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
SURFACE = ROOT / "craft_suite_api" / "surface"
GENERATED = SURFACE / "upstream" / "generated"
PROMPTS = ROOT / "craft_suite_api" / "prompts"
GENERATOR = "scripts/generate_command_tools.py"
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
    from craft_suite_api.command_classes import DESTRUCTIVE, TOOLS, declared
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
                bool(t.annotations and t.annotations.destructive_hint),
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
            declared(app, t.name, TOOLS).effect == DESTRUCTIVE,
        )
        for t in listed
    }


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
            # JSON-literal only: keys sorted, no non-literal values.
            rows.append(
                (
                    app,
                    name[len(app) + 1 :],
                    description,
                    json.loads(json.dumps(schema, sort_keys=True)),
                    destructive,
                )
            )
    return rows


TASK = "app-commands"
#: The one prompt every command tool is linked to. The composed pack ontology
#: must stay under the engine's 2 MiB cap and each (prompt, tool) pair costs
#: a triple, so the specialist prompts that also name a tool are not linked
#: one by one; the operator prompt names them all.
LINK_PROMPT = "craft-suite-operator"
CONTRACT_DESCRIPTION = "Run the app command tools the prompts name."


def render(rows: list[tuple[str, str, str, dict[str, Any], bool]]) -> dict[str, str]:
    """The generated modules, keyed by their repository-relative path."""
    by_app: dict[str, list[str]] = {}
    for app, tool, *_ in rows:
        by_app.setdefault(app, []).append(f"{app}_{tool}")
    gen = str(GENERATED.relative_to(ROOT))
    modules = {
        f"{SURFACE.relative_to(ROOT)}/commands.py": _commands_module(by_app),
        f"{gen}/__init__.py": _init_module(by_app),
    }
    for app in by_app:
        own = "".join(
            "    UpstreamTool(\n"
            f"        {row_app!r},\n"
            f"        {tool!r},\n"
            f"        {description!r},\n"
            f"        {schema!r},\n"
            f"        {destructive!r},\n"
            "    ),\n"
            for row_app, tool, description, schema, destructive in rows
            if row_app == app
        )
        modules[f"{gen}/{app}.py"] = (
            f'"""The generated {app} command tools ({GENERATOR})."""\n'
            "\n"
            "from scion_sdk.surface_contracts import UpstreamTool\n"
            "\n"
            "UPSTREAM_TOOLS = (\n"
            f"{own}"
            ")\n"
        )
    return modules


def _commands_module(by_app: dict[str, list[str]]) -> str:
    steps = "".join(
        f"            ToolStep({name!r}, params=(), result=('result',)),\n"
        for names in by_app.values()
        for name in names
    )
    links = "".join(
        "    SurfaceLink(\n"
        f"        {TASK!r},\n"
        "        tools=(\n"
        + "".join(f"            {name!r},\n" for name in names)
        + "        ),\n"
        f"        prompts=({LINK_PROMPT!r},),\n"
        "        skills=(),\n"
        "    ),\n"
        for names in by_app.values()
    )
    return (
        f'"""The generated app command declarations ({GENERATOR})."""\n'
        "\n"
        "from scion_sdk.surface_contracts import SurfaceLink, ToolStep, ToolUseContract\n"
        "\n"
        "CONTRACTS = (\n"
        "    ToolUseContract(\n"
        f"        {TASK!r},\n"
        "        (\n"
        f"{steps}"
        "        ),\n"
        f"        {CONTRACT_DESCRIPTION!r},\n"
        "    ),\n"
        ")\n"
        "\n"
        "LINKS = (\n"
        f"{links}"
        ")\n"
    )


def _init_module(by_app: dict[str, list[str]]) -> str:
    names = [f"_{app.upper()}" for app in by_app]
    imports = "".join(
        f"from .{app} import UPSTREAM_TOOLS as _{app.upper()}\n" for app in by_app
    )
    body = "UPSTREAM_TOOLS = ()\n"
    if names:
        body = (
            "UPSTREAM_TOOLS = (\n    "
            + names[0]
            + "".join(f"\n    + {name}" for name in names[1:])
            + "\n)\n"
        )
    return (
        '"""The generated app command tools, in served order."""\n\n'
        + imports
        + "\n"
        + body
    )


def _canon(source: str) -> list[str]:
    """The module's assignments as parsed values, so formatting does not matter."""
    tree = ast.parse(source)
    return [ast.dump(node.value) for node in tree.body if isinstance(node, ast.Assign)]


def _stale(rendered: dict[str, str]) -> list[Path]:
    """Generated app modules on disk the current rows no longer name."""
    known = {ROOT / path for path in rendered}
    return [
        path
        for path in GENERATED.glob("*.py")
        if path.name != "__init__.py" and path not in known
    ]


def _check(rendered: dict[str, str]) -> int:
    """Exit 1 when the modules on disk differ from the rendered ones."""
    drift = False
    for path in _stale(rendered):
        drift = True
        print(f"{path.name}: an app no longer names its commands")
    for path, source in rendered.items():
        target = ROOT / path
        try:
            current = target.read_text(encoding="utf-8")
        except FileNotFoundError:
            current = None
        drift |= current is None or _canon(current) != _canon(source)
    return 1 if drift else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    rendered = render(asyncio.run(collect()))
    if args.write:
        for path, source in rendered.items():
            target = ROOT / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source, encoding="utf-8")
        for path in _stale(rendered):
            path.unlink()
        return 0
    return _check(rendered)


if __name__ == "__main__":
    sys.exit(main())
