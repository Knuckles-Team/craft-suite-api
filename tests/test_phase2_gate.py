"""CONN-CRAFT-SUITE-API-APPS-R010: phase 2 gate — full registry, remote and bridge.

Phase 2 enables all nineteen declarations and proves the three halves of the
spec, against the fixture app CLIs (tests/fixtures/fake_app_cli.py):

- one app that dies at spawn (filmcraft) shows ``Backoff`` while the
  other eighteen stay callable under the default ``warn`` strategy;
- the example overlays of R005 and R006 switch one app's transport mode on
  the served registry: the remote example as shipped (photocraft goes
  ``http``) and the bridge example's shape (figcraft goes ``bridge``);
- a fixture app whose tool surface drifted (effectcraft) reports
  ``Degraded`` against its pinned baseline fingerprint (R914.11).

The gate stays well under the suite's timeout budget: no real app binary is
ever resolved, every child is a fixture on a temporary PATH.
"""

from __future__ import annotations

import asyncio
import tomllib
from pathlib import Path

import pytest
from fastmcp import Client
from scion_sdk.testing.approval import issue_approval

from craft_suite_api.backend import operation_count
from craft_suite_api.upstreams import (
    APPS,
    NAMESPACES,
    READ_ROOTS_SETTING,
    WRITE_ROOTS_SETTING,
)

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R010")

REPO = Path(__file__).resolve().parents[1]
REMOTE_EXAMPLE = REPO / "docs" / "remote-upstreams.example.toml"
BRIDGE_EXAMPLE = REPO / "docs" / "bridge-upstreams.example.toml"

#: The app that dies before the handshake; the app with the drifted surface.
DIE_APP = "filmcraft"
DRIFT_APP = "effectcraft"


@pytest.fixture(autouse=True)
def _approvals(approval_verifier):
    """The verifier that redeems the approvals these tests issue."""


async def _settled(client) -> dict:
    """The status of every app once each has started or failed."""
    async with asyncio.timeout(50):
        while True:
            result = await client.call_tool("registry_status", {})
            entries = {e["name"]: e for e in result.structured_content["result"]}
            if "Unconfigured" not in {e["state"] for e in entries.values()}:
                return entries
            await asyncio.sleep(0.1)


async def _read(client, app: str):
    # An app tool without a stated effect asks (scion-sdk 0.18).
    tool, arguments = f"{NAMESPACES.get(app) or app}_read_demo", {"value": app}
    meta = {"arbora/approval_ref": issue_approval(tool, arguments)}
    return await client.call_tool(tool, arguments, meta=meta, raise_on_error=False)


async def _full_gate(server) -> dict:
    """One dying app and one with another surface; the other seventeen are called."""
    async with Client(server, mode="legacy") as client:
        listed = len(await client.list_tools())
        assert listed == operation_count() + 1 + 3 * len(APPS)
        entries = await _settled(client)
        assert entries[DIE_APP]["last_error_code"] == "UPSTREAM_SPAWN_FAILED"
        assert entries[DRIFT_APP]["reason"] == "drifted"
        for app in APPS:
            result = await _read(client, app)
            if app == DIE_APP:
                assert "UPSTREAM_SPAWN_FAILED" in result.content[0].text
            elif app == DRIFT_APP:
                # Its effect was stated for the recorded tool, so it is not called.
                assert "UPSTREAM_DRIFT_REFUSED" in result.content[0].text
            else:
                assert result.is_error is False, app
                assert result.structured_content["value"] == app
        assert len(await client.list_tools()) == listed
    return {name: entry["state"] for name, entry in entries.items()}


def _served_kinds() -> dict[str, str]:
    """Serve the registry with the overlay in effect; each app's kind.

    The served check is the strongest validation: a refused overlay would
    fall back to the base declarations (all stdio) and fail the assertion.
    """
    from craft_suite_api.mcp_server import build_server

    async def kinds() -> dict[str, str]:
        async with Client(build_server(command_args=[])) as client:
            result = await client.call_tool("registry_status", {})
            return {
                entry["name"]: entry["kind"]
                for entry in result.structured_content["result"]
            }

    return asyncio.run(kinds())


def test_all_upstreams_isolated_failure_and_overlays(
    app_cli_factory, serve_apps, monkeypatch
) -> None:
    # Hygiene: no root grants, no disabled list, no pre-activation, no
    # overlay of an ambient environment.
    for var in (
        READ_ROOTS_SETTING,
        WRITE_ROOTS_SETTING,
        "SCION_UPSTREAMS_DISABLED",
        "SCION_UPSTREAM_ACTIVATION",
        "SCION_UPSTREAMS_FILE",
    ):
        monkeypatch.delenv(var, raising=False)

    # (b) the remote example overlay, exactly as shipped: one app goes
    # http, eighteen stay stdio.
    monkeypatch.setenv("SCION_UPSTREAMS_FILE", str(REMOTE_EXAMPLE))
    kinds = _served_kinds()
    assert len(kinds) == len(APPS) == 19
    assert kinds["photocraft"] == "http"
    assert {name: kind for name, kind in kinds.items() if name != "photocraft"} == {
        name: "stdio" for name in APPS if name != "photocraft"
    }

    # (b) the bridge example, exactly as shipped: figcraft goes bridge,
    # eighteen stay stdio; the entry holds a loopback address and a token
    # reference, never a token value.
    entry = tomllib.loads(BRIDGE_EXAMPLE.read_text(encoding="utf-8"))["upstream"][0]
    assert entry["name"] == "figcraft"
    assert entry["kind"] == "bridge"
    assert entry["bridge"]["address"] == "127.0.0.1:47001"
    assert entry["bridge"]["token_ref"] == "env://CRAFT_SUITE_BRIDGE_TOKEN"  # noqa: V106 — test assertion, token_ref not value
    monkeypatch.setenv("SCION_UPSTREAMS_FILE", str(BRIDGE_EXAMPLE))
    kinds = _served_kinds()
    assert kinds["figcraft"] == "bridge"
    assert {name: kind for name, kind in kinds.items() if name != "figcraft"} == {
        name: "stdio" for name in APPS if name != "figcraft"
    }
    monkeypatch.delenv("SCION_UPSTREAMS_FILE")

    # (a) + (c) the nineteen fixture apps: one dies, one drifts,
    # eighteen callable.
    app_cli_factory(DIE_APP, die=True)
    app_cli_factory(DRIFT_APP, drift=True)
    for app in APPS:
        if app not in (DIE_APP, DRIFT_APP):
            app_cli_factory(app)

    monkeypatch.setenv("SCION_UPSTREAMS_CONNECT_TIMEOUT_S", "5")
    states = asyncio.run(_full_gate(serve_apps(*APPS)))
    assert states == {
        **{app: "Ready" for app in APPS if app not in (DIE_APP, DRIFT_APP)},
        DIE_APP: "Backoff",
        DRIFT_APP: "Degraded",
    }
