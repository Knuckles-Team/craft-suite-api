"""CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012: the connector declares its whole surface."""

import asyncio
import importlib.util
import shutil
from pathlib import Path

import pytest
from scion_sdk.surface_contracts import load_surface
from scion_sdk.testing.surface_check import surface_check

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


def test_the_declared_command_tools_match_the_app_registries() -> None:
    """The declarations equal what the installed app engines register.

    Reads each app's command registry from its CLI, so it runs where the app
    binaries are installed (the serving image); the offline checks above
    cover every other environment.
    """
    generator = _generator()
    apps = generator.named_tools()
    missing = [app for app in apps if shutil.which(f"{app}-cli") is None]
    if missing:
        pytest.skip(f"app CLIs not installed: {', '.join(sorted(missing))}")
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
