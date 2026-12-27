"""CONN-CRAFT-SUITE-API-APPS-R026: the effect of an app tool comes from its documentation."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastmcp import Client, FastMCP
from fastmcp.exceptions import ToolError
from scion_sdk.mcp.declared_effects import DeclareToolEffects
from scion_sdk.tool_labels import CALLER_ANSWERS

from craft_suite_api.app_command_build import catalog_command_tools
from craft_suite_api.connector_contracts import EFFECTS, UPSTREAM_TOOLS
from craft_suite_api.surface.app_effects import REVIEWS, SOURCES
from craft_suite_api.surface.app_reviews.review import AppReview
from craft_suite_api.upstreams import APPS

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R026")

MANIFEST = Path(__file__).parent / "apps.manifest.json"


def test_a_tool_without_a_line_of_evidence_asks() -> None:
    declared = {tool.name: tool for tool in UPSTREAM_TOOLS}
    assert set(REVIEWS) <= set(declared)
    for name, tool in declared.items():
        review = REVIEWS.get(name)
        if review is None:
            assert EFFECTS[name] == "destructive", name
            continue
        assert isinstance(review, AppReview)
        assert review.effect == EFFECTS[name]
        assert review.method == tool.tool
        assert review.reaches and review.changes, name
        nothing = review.changes.startswith("nothing; ")
        assert nothing is (review.effect == "read"), name


def test_the_read_release_is_the_pinned_one() -> None:
    pinned = {
        app["app"]: app["url"].split("/releases/download/")
        for app in json.loads(MANIFEST.read_text(encoding="utf-8"))["apps"]
    }
    assert SOURCES == {
        app: f"{project}/tree/{file.split('/')[0]}"
        for app, (project, file) in pinned.items()
    }


async def test_a_documented_read_is_served_as_one_and_any_other_asks() -> None:
    server = FastMCP("fixture")
    for name in REVIEWS:
        server.tool(name=name)(lambda: "")
    server.add_transform(DeclareToolEffects(package="craft_suite_api"))
    async with Client(server) as client:
        served = {tool.name: tool.annotations for tool in await client.list_tools()}
    for name, review in REVIEWS.items():
        assert served[name].read_only_hint is (review.effect == "read"), name
        assert served[name].destructive_hint is (review.effect != "read"), name


def test_what_leaves_the_app_or_runs_any_command_asks() -> None:
    for name, review in REVIEWS.items():
        if review.reaches in {"any command", "files", "write root"}:
            assert review.effect == "destructive", name


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R006")
async def test_no_command_tool_lets_the_caller_confirm() -> None:
    tools = {
        name: tool for app in APPS for name, tool in catalog_command_tools(app).items()
    }
    assert "anicraft_cmd_file_save" in tools
    for name, tool in tools.items():
        assert not CALLER_ANSWERS & set(tool.parameters["properties"]), name
        assert not CALLER_ANSWERS & set(tool.parameters.get("required", ())), name
    with pytest.raises(ToolError, match="SELF_CONFIRMED: confirm"):
        await tools["anicraft_cmd_file_save"].run({"confirm": True})
