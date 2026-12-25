"""What each suite app serves, recorded from the pinned releases (CONN-CRAFT-SUITE-API-APPS-R027).

``craft_suite_api/catalog/<app>.json`` holds the version of the app, its own MCP tools as
its server lists them and the entries of its command registry as the app documents them.
``scripts/refresh_catalog.py`` writes the files from the real apps, and ``--check``
compares them. The server, the pack, the declarations and the generated content all read
these files, so none of them can name a tool that the others do not have.
"""

from __future__ import annotations

import functools
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from mcp_types import Tool

__all__ = ["CATALOG_DIR", "AppCatalog", "app_catalog", "catalog_text", "stable_entry"]

CATALOG_DIR = Path(__file__).resolve().parent / "catalog"

#: What an app says about the moment of the listing and not about the command.
_MOMENT = frozenset(
    {"enabled", "disabledReason", "disabled_reason", "why", "host", "icon"}
)
#: Key bindings; a caller of a tool has no keyboard.
_KEYS = frozenset(
    {"shortcut", "shortcuts", "defaultShortcut", "shortcut_mac", "keywords", "aliases"}
)


@dataclass(frozen=True)
class AppCatalog:
    """The recorded surface of one app."""

    app: str
    version: str
    tools: tuple[Tool, ...]
    commands: tuple[dict[str, Any], ...]

    def tool(self, name: str) -> Tool:
        """The app's own tool ``name``."""
        return next(tool for tool in self.tools if tool.name == name)


@functools.cache
def app_catalog(app: str) -> AppCatalog:
    """The catalog that the package ships for ``app``."""
    document = json.loads((CATALOG_DIR / f"{app}.json").read_text(encoding="utf-8"))
    return AppCatalog(
        app=document["app"],
        version=document["version"],
        tools=tuple(Tool.model_validate(tool) for tool in document["tools"]),
        commands=tuple(document["commands"]),
    )


def stable_entry(entry: dict[str, Any]) -> dict[str, Any]:
    """A registry entry without what depends on the open document or a keyboard."""
    return {
        key: value
        for key, value in entry.items()
        if key not in _MOMENT | _KEYS and value not in (None, "")
    }


def catalog_text(catalog: AppCatalog) -> str:
    """The file of a catalog: one line per tool and command, so a diff names them."""

    def lines(items: Any) -> str:
        texts = (
            json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            for item in items
        )
        return ",\n".join(texts)

    tools = sorted(catalog.tools, key=lambda tool: tool.name)
    dumped = [
        t.model_dump(mode="json", by_alias=True, exclude_none=True) for t in tools
    ]
    commands = sorted(catalog.commands, key=lambda entry: str(entry["id"]))
    return (
        f'{{"app":{json.dumps(catalog.app)},"version":{json.dumps(catalog.version)},\n'
        f'"tools":[\n{lines(dumped)}\n],\n"commands":[\n{lines(commands)}\n]}}\n'
    )
