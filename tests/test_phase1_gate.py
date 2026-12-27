"""CONN-CRAFT-SUITE-API-APPS-R009: phase 1 gate — the facade MVP with three apps.

Phase 1 declares photocraft, wordcraft and solidcraft only and proves,
against the fixture app CLIs (tests/fixtures/fake_app_cli.py), all five of
the spec: the first list (backend, status and every tool of the three apps), a read
call without any activation, a write call whose elicitation reaches the client exactly
once, the state of each app, and no root
flag on the child command line while the root settings are unset. The
opt-in live smoke (CRAFT_SUITE_LIVE=1) is not part of this gate: the CI
gate never needs the real CLIs.
"""

from __future__ import annotations

import asyncio
import json

import pytest
from scion_sdk.testing.approval import issue_approval

from craft_suite_api.backend import NAMESPACE, tool_names

PHASE1 = ("photocraft", "wordcraft", "solidcraft")
TIER1 = frozenset(f"{NAMESPACE}_{name}" for name in tool_names().values())
REGISTRY = frozenset({"registry_status"})

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R009")


def _make_handler(elicited: list):
    """The client-side elicitation handler: counts every reach and accepts.

    fastmcp Client passes one call per server-initiated elicitation to the
    ``elicitation_handler``; the MCP SDK session advertises the elicitation
    capability only because this handler is set, which is what the registry
    checks before it forwards an upstream's question to the client.
    """

    async def handler(message, response_type, params, request_context):
        schema = getattr(params, "requested_schema", None) or {}
        elicited.append((message, schema))
        if set(schema.get("properties", {})) == {"value"}:
            choice = schema["properties"]["value"]
            enum = choice.get("enum")
            if enum:
                return {"value": enum[0]}
            one_of = choice.get("oneOf")
            if one_of:
                return {"value": one_of[0].get("const")}
            return {"value": True}
        return {"value": True}

    return handler


@pytest.fixture(autouse=True)
def _approvals(approval_verifier):
    """The verifier that redeems the approvals these tests issue."""


def _approved(tool: str, arguments: dict) -> dict:
    """The call with its approval: an app tool without a stated effect asks."""
    meta = {"arbora/approval_ref": issue_approval(tool, arguments)}
    return {"name": tool, "arguments": arguments, "meta": meta}


async def _all_ready(client) -> None:
    async with asyncio.timeout(40):
        while True:
            result = await client.call_tool("registry_status", {})
            entries = result.structured_content["result"]
            if {e["name"] for e in entries if e["state"] == "Ready"} == set(PHASE1):
                return
            await asyncio.sleep(0.05)


ALL_TOOLS = frozenset(
    f"{app}_{tool}"
    for app in PHASE1
    for tool in ("read_demo", "write_demo", "ask_once")
)


async def _gate(server, elicited: list) -> dict:
    """All five phase 1 checks in one session of the production server."""
    from fastmcp import Client

    observations: dict = {}
    # The gate client sits on the handshake era: the pooled upstream clients
    # are pinned legacy too, and the registry's elicitation pass-through
    # (R914.10) forwards over the handshake-era back channel.
    async with Client(
        server,
        mode="legacy",
        elicitation_handler=_make_handler(elicited),
    ) as client:
        # (a) the first list holds every tool of every app.
        listed = {tool.name for tool in await client.list_tools()}
        assert listed == TIER1 | REGISTRY | ALL_TOOLS

        # (b) a read call, with no activation before it.
        result = await client.call_tool(
            **_approved("photocraft_read_demo", {"value": "gate"})
        )
        assert result.is_error is False
        observations["read"] = result.structured_content
        assert result.structured_content == {"value": "gate", "extra": ""}

        # (c) a write call whose elicitation reaches the client exactly once.
        result = await client.call_tool(
            **_approved("photocraft_write_demo", {"value": "gate"})
        )
        assert result.is_error is False
        observations["write"] = result.structured_content
        assert result.structured_content == {"written": "gate"}
        observations["elicited"] = list(elicited)
        assert len(elicited) == 1

        # (d) every app started by itself.
        await _all_ready(client)
    return observations


def test_three_app_mvp_with_fixture_clis(
    app_cli_factory, serve_apps, tmp_path, monkeypatch
) -> None:
    argv_log = tmp_path / "argv.jsonl"
    # (e) observe the child command lines through the fixture knob.
    monkeypatch.setenv("FAKE_APP_CLI_ARGV_FILE", str(argv_log))
    for app in PHASE1:
        app_cli_factory(app)
    # Pass the argv knob through to the registry-spawned fixture children.
    monkeypatch.setenv(
        "SCION_UPSTREAMS_INHERIT_ENV", "PATH,HOME,LANG,FAKE_APP_CLI_ARGV_FILE"
    )
    elicited: list = []
    observations = asyncio.run(_gate(serve_apps(*PHASE1), elicited))

    # The one elicitation the client received is the write confirmation.
    message, schema = observations["elicited"][0]
    assert message == "Confirm writing 'gate'?"
    assert schema.get("required") == ["value"]

    # (e) every child ran with no root flag in its command line.
    lines = argv_log.read_text(encoding="utf-8").splitlines()
    assert lines, "no fixture child was spawned"
    for line in lines:
        argv = json.loads(line)
        assert argv[0] == "mcp"
        assert "--automation-read-root" not in argv
        assert "--automation-write-root" not in argv
