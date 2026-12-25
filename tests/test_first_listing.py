"""CONN-CRAFT-SUITE-API-APPS-R007, R018, R027: every tool is listed from the first moment."""

from __future__ import annotations

import asyncio
import json

import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError
from scion_sdk.connector import build_server
from scion_sdk.testing.approval import issue_approval

from craft_suite_api.app_catalog import app_catalog
from craft_suite_api.app_dispatch import DISPATCH
from craft_suite_api.backend import NAMESPACE, tool_names
from craft_suite_api.connector_contracts import EFFECTS, UPSTREAM_TOOLS
from craft_suite_api.upstreams import APPS

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R007")

BACKEND = frozenset(f"{NAMESPACE}_{name}" for name in tool_names().values())
STATUS = "registry_status"
FIXTURE_TOOLS = ("read_demo", "write_demo", "ask_once")


@pytest.fixture(autouse=True)
def _approvals(approval_verifier):
    """The verifier that redeems the approvals these tests issue."""


def _approved(tool: str, arguments: dict) -> dict:
    meta = {"arbora/approval_ref": issue_approval(tool, arguments)}
    return {"name": tool, "arguments": arguments, "meta": meta}


async def _states(client) -> dict[str, dict]:
    result = await client.call_tool(STATUS, {})
    return {e["namespace"]: e for e in result.structured_content["result"]}


async def test_the_whole_suite_is_listed_without_any_app(monkeypatch, tmp_path) -> None:
    """No app is installed here, and still no tool of any app is missing."""
    monkeypatch.setenv("PATH", str(tmp_path))
    _, server = build_server("craft_suite_api", command_args=[])
    async with Client(server) as client:
        listed = [tool.name for tool in await client.list_tools()]
    assert len(listed) == len(set(listed))
    assert set(listed) == BACKEND | {STATUS} | {tool.name for tool in UPSTREAM_TOOLS}
    own = sum(len(app_catalog(app).tools) for app in APPS)
    commands = sum(
        len(app_catalog(app).commands) for app in APPS if DISPATCH[app].generate
    )
    assert len(listed) == len(BACKEND) + 1 + own + commands


@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R027")
def test_every_app_has_a_catalog_and_every_tool_an_effect() -> None:
    for app in APPS:
        catalog = app_catalog(app)
        assert catalog.app == app
        assert catalog.version
        assert catalog.tools, app
        assert bool(catalog.commands) is DISPATCH[app].generate, app
    for tool in UPSTREAM_TOOLS:
        assert EFFECTS[tool.name] in {"read", "write", "destructive"}
        assert tool.destructive is (EFFECTS[tool.name] == "destructive")


@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R004")
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R018")
async def test_an_app_starts_by_itself_and_an_absent_one_keeps_its_tools(
    app_cli_factory, serve_apps, monkeypatch, tmp_path
) -> None:
    argv_log = tmp_path / "argv.jsonl"
    monkeypatch.setenv("FAKE_APP_CLI_ARGV_FILE", str(argv_log))
    monkeypatch.setenv(
        "SCION_UPSTREAMS_INHERIT_ENV", "PATH,HOME,LANG,FAKE_APP_CLI_ARGV_FILE"
    )
    app_cli_factory("alpha")  # beta-cli is not on the PATH
    server = serve_apps("alpha", "beta")
    both = {f"{app}_{tool}" for app in ("alpha", "beta") for tool in FIXTURE_TOOLS}
    async with Client(server) as client:
        assert {t.name for t in await client.list_tools()} == BACKEND | {STATUS} | both
        read = await client.call_tool(**_approved("alpha_read_demo", {"value": "hi"}))
        assert read.structured_content == {"value": "hi", "extra": ""}
        with pytest.raises(ToolError, match="UPSTREAM_SPAWN_FAILED.*not sent"):
            await client.call_tool(**_approved("beta_read_demo", {"value": "hi"}))
        states = await _states(client)
        assert states["alpha"]["state"] == "Ready"
        assert states["beta"]["state"] == "Backoff"
        assert states["beta"]["last_error_code"] == "UPSTREAM_SPAWN_FAILED"
        assert both <= {t.name for t in await client.list_tools()}
    # One process, and no root flag, because no root is set.
    lines = [json.loads(line) for line in argv_log.read_text().splitlines()]
    assert lines == [["mcp"]]


@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R018")
async def test_the_apps_start_side_by_side_without_a_call(
    app_cli_factory, serve_apps
) -> None:
    for app in ("alpha", "beta"):
        app_cli_factory(app)
    async with Client(serve_apps("alpha", "beta")) as client:
        async with asyncio.timeout(40):
            while {e["state"] for e in (await _states(client)).values()} != {"Ready"}:
                await asyncio.sleep(0.05)
