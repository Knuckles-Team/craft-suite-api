#!/usr/bin/env python
"""Record what the real suite apps serve, or compare it (CONN-CRAFT-SUITE-API-APPS-R027).

  --write   start every app and write craft_suite_api/catalog/<app>.json
  --check   start every app and compare; each difference is named, exit 1

The apps are the ``<app>-cli`` programs on the PATH. ``scripts/fetch_apps.py`` downloads
the pinned releases; ``--apps DIR`` puts the programs of such a folder first. The apps run
side by side with an empty home of their own.
"""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
import tempfile
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from fastmcp import Client
from fastmcp.client.transports import StdioTransport

from craft_suite_api.app_catalog import (
    CATALOG_DIR,
    AppCatalog,
    app_catalog,
    catalog_text,
    stable_entry,
)
from craft_suite_api.app_dispatch import DISPATCH
from craft_suite_api.app_registry import parse_registry
from craft_suite_api.upstreams import APPS, EXTRA_ARGS

TIMEOUT_S = 90.0


async def recorded(app: str, home: Path) -> AppCatalog:
    """The surface of the running app."""
    dispatch = DISPATCH[app]
    environment = {**os.environ, "HOME": str(home), "XDG_RUNTIME_DIR": str(home)}
    transport = StdioTransport(
        f"{app}-cli", ["mcp", *EXTRA_ARGS.get(app, ())], env=environment
    )
    async with Client(transport, timeout=TIMEOUT_S, mode="legacy") as client:
        info = await client.session.initialize()
        tools = await client.list_tools()
        entries: list[dict[str, Any]] = []
        if dispatch.generate:
            result = await client.call_tool(
                dispatch.list_tool, dict(dispatch.list_args), raise_on_error=False
            )
            text = "".join(getattr(block, "text", "") for block in result.content)
            entries = parse_registry(text, result.structured_content)
            if not entries:
                raise SystemExit(f"{app}: the command registry is not readable")
    return AppCatalog(
        app=app,
        version=str(info.server_info.version or ""),
        tools=tuple(tools),
        commands=tuple(stable_entry(entry) for entry in entries),
    )


async def record_all(apps: Iterable[str]) -> list[AppCatalog]:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        homes = {app: Path(folder) / app for app in apps}
        for home in homes.values():
            home.mkdir()
        return await asyncio.gather(*(recorded(a, h) for a, h in homes.items()))


def _compared(kind: str, ours: dict[str, Any], theirs: dict[str, Any]) -> list[str]:
    """What only one side has, and what both have in another form."""
    both = sorted(ours.keys() & theirs.keys())
    return [
        *(f"{kind} {n} is not recorded" for n in sorted(ours.keys() - theirs.keys())),
        *(f"{kind} {n} is not served" for n in sorted(theirs.keys() - ours.keys())),
        *(f"{kind} {n} is described otherwise" for n in both if ours[n] != theirs[n]),
    ]


def _named(catalog: AppCatalog) -> tuple[dict[str, Any], dict[str, Any]]:
    """The tools and the commands of a catalog by name."""
    tools = {tool.name: tool for tool in catalog.tools}
    return tools, {entry["id"]: entry for entry in catalog.commands}


def differences(live: AppCatalog, recorded_: AppCatalog) -> list[str]:
    """Every tool and command that one side lacks or states otherwise."""
    (tools, commands), (known_tools, known_commands) = _named(live), _named(recorded_)
    found = _compared("version", {live.version: 0}, {recorded_.version: 0})
    found += _compared("tool", tools, known_tools)
    found += _compared("command", commands, known_commands)
    return [f"{live.app}: {line}" for line in found]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    parser.add_argument("--apps", type=Path, help="folder of fetched app packages")
    args = parser.parse_args(argv)
    if args.apps:
        bins = [str(path) for path in sorted(args.apps.glob("*/usr/bin"))]
        os.environ["PATH"] = os.pathsep.join([*bins, os.environ["PATH"]])
    found: list[str] = []
    for live in asyncio.run(record_all(APPS)):
        if args.write:
            CATALOG_DIR.mkdir(exist_ok=True)
            path = CATALOG_DIR / f"{live.app}.json"
            path.write_text(catalog_text(live), encoding="utf-8")
        else:
            found += differences(live, app_catalog(live.app))
        print(f"{live.app} {live.version}: {len(live.tools)} + {len(live.commands)}")
    for line in found:
        print(f"CATALOG_STALE: {line}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
