"""Every prompt states what it changes and waits for approval on each destructive tool it names (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R085)."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

import pytest

from craft_suite_api.approval import (
    APPROVAL_TOOLS,
    DeclareApprovalTools,
    approval_effect,
)
from craft_suite_api.backend_write_class import write_is_destructive
from craft_suite_api.surface.upstream import UPSTREAM_TOOLS

pytestmark = [pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R085")]

PROMPTS = Path(__file__).resolve().parents[1] / "craft_suite_api" / "prompts"
MARK = "Changes and approval:"
#: Backend tools a hand-written prompt names, by their served name.
BACKEND_NAMED = ("craft_suite_omni_api_image_generate_handler",)


def _documents() -> dict[str, dict]:
    return {
        path.stem: json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(PROMPTS.glob("*.json"))
    }


def approval_gaps(document: dict, destructive: set[str]) -> list[str]:
    """What a prompt lacks for the destructive tools it names."""
    agent = document.get("agent") or {}
    text = json.dumps(document)
    named = {t for t in destructive if t in text}
    listed = {
        entry.removeprefix("call ")
        for entry in (agent.get("guardrails") or {}).get("approval_required") or []
    }
    gaps = [f"{tool} is not listed for approval" for tool in sorted(named - listed)]
    directive = document.get("instructions", {}).get("core_directive", "")
    if named and "approval" not in directive.lower():
        gaps.append("the directive does not say approval is needed")
    return gaps


def _destructive_names() -> set[str]:
    return {*APPROVAL_TOOLS, *BACKEND_NAMED}


def test_every_tool_that_sends_overwrites_or_runs_a_script_is_declared() -> None:
    declared = {
        f"{tool.upstream}_{tool.tool}": tool.destructive for tool in UPSTREAM_TOOLS
    }
    missing = [name for name in APPROVAL_TOOLS if name not in declared]
    assert missing == [], missing
    undeclared = [name for name in APPROVAL_TOOLS if not declared[name]]
    assert undeclared == [], undeclared


def test_the_served_app_tool_carries_the_destructive_declaration() -> None:
    from fastmcp import FastMCP

    server = FastMCP("probe")
    names = [*APPROVAL_TOOLS, "anicraft_cmd_file_export_png", "photocraft_doc_inspect"]
    for name in names:

        @server.tool(name=name)
        def _tool() -> str:
            return "ok"

    server.add_transform(DeclareApprovalTools())
    tools = {tool.name: tool for tool in asyncio.run(server.list_tools())}
    for name in names:
        hint = getattr(tools[name].annotations, "destructive_hint", None)
        assert (hint is True) == bool(approval_effect(name)), name


def test_the_backend_declares_generation_account_and_publishing_writes() -> None:
    assert write_is_destructive("post", "generation", "omni_gen_image_generate")
    assert write_is_destructive("post", "account", "create_api_key")
    assert write_is_destructive("post", "write", "create_comment")
    assert write_is_destructive("post", "write", "change_media_file_visibility")
    assert write_is_destructive("delete", "write", "delete_tag")
    assert not write_is_destructive("post", "generation", "omni_gen_image_cost")
    assert not write_is_destructive("post", "upload", "upload_image_media_file")
    assert not write_is_destructive("get", "read", "list_media_files")


def test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names() -> None:
    destructive = _destructive_names()
    for name, document in _documents().items():
        assert approval_gaps(document, destructive) == [], name


def test_every_prompt_states_what_it_changes_and_what_waits() -> None:
    for name, document in _documents().items():
        assert MARK in document["instructions"]["core_directive"], name


def test_a_prompt_that_drops_the_approval_is_refused() -> None:
    tool = "mailcraft_send_message"
    bare = {
        "instructions": {"core_directive": f"Call {tool} now."},
        "agent": {"tools": [tool], "guardrails": {"approval_required": []}},
    }
    assert approval_gaps(bare, {tool}) == [
        f"{tool} is not listed for approval",
        "the directive does not say approval is needed",
    ]
    covered = {
        "instructions": {"core_directive": f"Call {tool} only after approval."},
        "agent": {
            "tools": [tool],
            "guardrails": {"approval_required": [f"call {tool}"]},
        },
    }
    assert approval_gaps(covered, {tool}) == []
