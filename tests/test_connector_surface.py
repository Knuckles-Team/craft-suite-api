"""CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012: the connector declares its whole surface."""

import asyncio
import importlib.util
import os
from pathlib import Path

import pytest
from fastmcp import Client
from fastmcp.client.transports import StdioTransport
from scion_sdk.surface_contracts import load_surface
from scion_sdk.testing.surface_check import surface_check

from craft_suite_api.app_command_build import _read_registry
from craft_suite_api.app_dispatch import DISPATCH
from craft_suite_api.command_classes import (
    COMMANDS,
    TOOLS,
    class_table,
    unclassified,
)
from craft_suite_api.upstreams import UPSTREAMS

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012")

ROOT = Path(__file__).resolve().parent.parent


def _generator():
    """The command-tool generator script, loaded by path (scripts/ is not a package)."""
    spec = importlib.util.spec_from_file_location(
        "generate_command_tools", ROOT / "scripts" / "generate_command_tools.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _declared_commands() -> dict:
    declaration = load_surface("craft_suite_api")
    return {t.name: t for t in declaration.upstream_tools if "_cmd_" in t.name}


@pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1")
def test_the_served_surface_is_complete() -> None:
    """Contracts, links, locations, roles and agent prompts leave no gap."""
    assert surface_check("craft_suite_api") == []


def test_every_command_tool_a_prompt_names_is_declared() -> None:
    """Each ``<app>_cmd_*`` a prompt names has a declared object schema."""
    declared = _declared_commands()
    named = {n for names in _generator().named_tools().values() for n in names}
    assert named, "the prompts name no command tool"
    assert named == set(declared)
    for tool in declared.values():
        assert tool.description.strip()
        assert tool.input_schema.get("type") == "object"
        assert "action" not in tool.input_schema.get("properties", {})


def _apps_path() -> str:
    """``PATH`` with the app CLIs of the extracted packages in front."""
    root = os.environ.get("CRAFT_SUITE_APPS_DIR", "")
    assert root and Path(root).is_dir(), "CRAFT_SUITE_APPS_DIR names no directory"
    bins = [str(p) for p in sorted(Path(root).glob("*/usr/bin"))]
    assert bins, "no extracted app packages under CRAFT_SUITE_APPS_DIR"
    return os.pathsep.join([*bins, os.environ["PATH"]])


@pytest.mark.live_registry
def test_the_declared_command_tools_match_the_app_registries(monkeypatch) -> None:
    """The declarations equal what the app engines register.

    Reads each app's command registry from its CLI in the extracted app
    packages named by ``CRAFT_SUITE_APPS_DIR`` (``scripts/fetch_apps.py``
    fills it from ``tests/apps.manifest.json``). It fails when the packages
    are absent; the CI job ``Command registry`` runs it.
    """
    monkeypatch.setenv("PATH", _apps_path())
    generator = _generator()
    rows = asyncio.run(generator.collect())
    live = {
        f"{app}_{tool}": (description, schema, destructive)
        for app, tool, description, schema, destructive in rows
    }
    declared = _declared_commands()
    assert set(live) == set(declared)
    for name, (description, schema, destructive) in live.items():
        tool = declared[name]
        assert tool.description == description
        assert dict(tool.input_schema) == schema
        assert tool.destructive == destructive


async def _own_tools(command: str, args: tuple[str, ...]) -> set[str]:
    async with Client(StdioTransport(command, list(args)), timeout=60) as client:
        return {tool.name for tool in await client.list_tools()}


def _app_command(app: str) -> tuple[str, tuple[str, ...]]:
    decl = next(d for d in UPSTREAMS if d.name == app)
    return decl.command, tuple(decl.args)


def _compare(app: str, section: str, installed: set[str]) -> None:
    """The table names exactly what the installed app version has."""
    assert installed, f"{app} listed nothing"
    assert unclassified(app, installed, section) == [], f"{app}: classify these"
    table = {n for group in class_table()[app][section].values() for n in group}
    assert table - installed == set(), f"{app}: no longer in the app"


# spec: CONN-CRAFT-SUITE-API-APPS-R026
@pytest.mark.live_registry
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R026")
@pytest.mark.parametrize("app", list(DISPATCH))
def test_every_tool_of_the_installed_app_has_a_class(app, monkeypatch) -> None:
    """A tool without a class fails here with its name."""
    monkeypatch.setenv("PATH", _apps_path())
    _compare(app, TOOLS, asyncio.run(_own_tools(*_app_command(app))))


# spec: CONN-CRAFT-SUITE-API-APPS-R026
@pytest.mark.live_registry
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R026")
@pytest.mark.parametrize("app", [a for a, d in DISPATCH.items() if d.generate])
def test_every_command_of_the_installed_app_has_a_class(app, monkeypatch) -> None:
    """A command without a class fails here with its name.

    Until it has one, it is served as destructive.
    """
    monkeypatch.setenv("PATH", _apps_path())
    command, args = _app_command(app)
    served = asyncio.run(_read_registry(app, (command, *args), DISPATCH[app]))
    hints = {t.command_id: t.annotations.destructive_hint for t in served}
    assert all(hints[name] for name in unclassified(app, hints))
    _compare(app, COMMANDS, set(hints))
