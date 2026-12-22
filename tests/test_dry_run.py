"""CONN-CRAFT-SUITE-API-APPS-R025: an undocumented dry run never reaches an app."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from fastmcp import Client, FastMCP
from fastmcp.exceptions import ToolError
from scion_sdk.connector import build_server

from craft_suite_api.app_command_build import _refusal_tool, build_command_tools
from craft_suite_api.app_command_provider import AppCommandProvider
from craft_suite_api.app_dispatch import DISPATCH
from craft_suite_api.app_signature import documented_spellings
from craft_suite_api.app_warmup import (
    APP_REGISTRY_UNREADABLE,
    APP_WARMING,
    AppWarmup,
)
from craft_suite_api.dry_run import DryRunGuard

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R025")

SNAPSHOTS = Path(__file__).parent.parent / "content" / "snapshots"
RUN_SCHEMA = {"type": "object", "properties": {"id": {"type": "string"}}}
OPEN = {"type": "object", "additionalProperties": True}
ENTRIES = [
    {"id": "file.save", "label": "Save", "params": "{path?: str}"},
    {"id": "file.relink", "label": "Relink", "params": "{folder, dryRun?: bool}"},
    {"id": "file.print", "label": "Print", "params": "{output?, dryRun?: bool}"},
    # Documented past the point where the served description is cut.
    {
        "id": "sketch.trim",
        "label": "Trim",
        "params": f"plane: {'x' * 2000}; dry_run?: bool (report only)",
    },
]


class Loaded(AppCommandProvider):
    """photocraft's commands, set by the test and never read from an app."""

    def start(self) -> None:
        return None


class App:
    """A server with photocraft's commands and one lightcraft tool of its own."""

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []
        self.server = FastMCP("fixture")
        self.commands = Loaded({"photocraft": ("photocraft-cli", "mcp")}, wait_s=0)
        self.server.add_middleware(DryRunGuard(self.commands))
        self.server.add_provider(self.commands)

        @self.server.tool(name="photocraft_command_run")
        def run(id: str, params: dict | str | None = None) -> dict:
            """Run a command. Params: {id, params?, dryRun?: bool}"""
            self.calls.append({"id": id, "params": params})
            return {"ok": True}

        for tool in build_command_tools(
            "photocraft",
            DISPATCH["photocraft"],
            entries=ENTRIES,
            run_schema=RUN_SCHEMA,
        ):
            self.commands._tools[tool.name] = tool
        self.commands.warmup.settle_ok("photocraft", len(ENTRIES))

    async def call(self, name: str, **arguments: Any) -> Any:
        async with Client(self.server) as client:
            return await client.call_tool(name, arguments)


# spec: CONN-CRAFT-SUITE-API-APPS-R025
@pytest.mark.parametrize("key", ["dry_run", "dryRun", "dry-run", "DryRun", "isDryRun"])
@pytest.mark.parametrize("value", [True, False, "true", None])
async def test_an_undocumented_dry_run_never_reaches_the_app(key, value) -> None:
    app = App()
    for name, arguments in (
        ("photocraft_cmd_file_save", {key: value}),
        ("photocraft_cmd_file_save", {"options": [{key: value}]}),
        ("photocraft_command_run", {"id": "file.save", "params": {key: value}}),
        ("photocraft_command_run", {"id": "not.known", "params": {key: value}}),
        ("photocraft_command_run", {"id": "file.save", "params": _text(key, value)}),
        ("photocraft_cmd_file_save", {"options": [_text("a", _text(key, value))]}),
    ):
        with pytest.raises(ToolError, match="DRY_RUN_UNDOCUMENTED.*no dry run"):
            await app.call(name, **arguments)
    assert app.calls == []


# spec: CONN-CRAFT-SUITE-API-APPS-R025
async def test_a_documented_dry_run_passes_in_the_documented_spelling() -> None:
    app = App()
    await app.call("photocraft_cmd_file_relink", folder="a", dryRun=True)
    await app.call("photocraft_cmd_sketch_trim", dry_run=True)
    await app.call("photocraft_command_run", id="file.relink", params={"dryRun": True})
    assert [c["params"] for c in app.calls] == [
        {"folder": "a", "dryRun": True},
        {"dry_run": True},
        {"dryRun": True},
    ]
    app.calls.clear()
    with pytest.raises(ToolError, match="documents dryRun"):
        await app.call("photocraft_cmd_file_relink", folder="a", dry_run=True)
    assert app.calls == []


# spec: CONN-CRAFT-SUITE-API-APPS-R025
async def test_a_loading_app_answers_a_dry_run_with_a_retryable_refusal() -> None:
    app = App()
    app.commands._tools.clear()
    app.commands.warmup = AppWarmup(["photocraft"])
    calls = (
        ("photocraft_command_run", {"id": "file.relink", "params": {"dryRun": True}}),
        ("photocraft_cmd_file_relink", {"folder": "a", "dryRun": True}),
    )
    async with Client(app.server) as client:
        for code in (APP_WARMING, APP_REGISTRY_UNREADABLE):
            for name, arguments in calls:
                result = await client.call_tool(name, arguments, raise_on_error=False)
                assert result.is_error
                assert result.structured_content["code"] == code
                assert result.structured_content["retryable"] is True
            app.commands.warmup.settle_failed("photocraft", exhausted=False)
    assert app.calls == []


# spec: CONN-CRAFT-SUITE-API-APPS-R025
@pytest.mark.parametrize(
    ("signature", "declared"),
    [
        ("{path?: str, dryRun?: bool}", ("dryRun",)),
        ('{"path": str | "data": base64, "dryRun"?: bool (the file\'s)}', ("dryRun",)),
        ("{path} | {folder, dry_run?}", ("dry_run",)),
        ("path: str; dry_run?: bool (report only)", ("dry_run",)),
        ({"properties": {"options": {"properties": {"dryRun": {}}}}}, ("dryRun",)),
        ("{path} does not support dryRun", ()),
        ("{path (dryRun is not supported)}", ()),
        ("{path} — to preview, use file.check {path, dryRun?: bool}", ()),
        ("{path} → {files, dryRun}", ()),
        ("path: str; to preview use file.check with dryRun: true", ()),
        ({"properties": {"path": {"description": "no dryRun"}}}, ()),
    ],
)
async def test_only_a_declared_parameter_is_documented(signature, declared) -> None:
    assert documented_spellings(None, signature) == declared


# spec: CONN-CRAFT-SUITE-API-APPS-R025
async def test_every_other_call_is_unchanged() -> None:
    app = App()
    await app.call("photocraft_cmd_file_save", path="a", note="a dry run", extra=1)
    assert app.calls[0]["params"] == {"path": "a", "note": "a dry run", "extra": 1}
    warming = "photocraft_cmd_file_open"
    app.commands._tools[warming] = _refusal_tool(
        warming, "photocraft", APP_WARMING, retry_after_s=1.0
    )
    with pytest.raises(ToolError, match=APP_WARMING):
        await app.call(warming, dryRun=True)


# spec: CONN-CRAFT-SUITE-API-APPS-R025
async def test_the_apps_own_tools_are_judged_by_their_documentation() -> None:
    documented = set()
    app = App()
    sent: list[str] = []
    for path in sorted(SNAPSHOTS.glob("*.tools.json")):
        listing = json.loads(path.read_text(encoding="utf-8"))
        for tool in listing["tools"]:
            name = f"{listing['app']}_{tool['name']}"
            signature = tool["description"].partition("Params:")[2]
            if documented_spellings(tool["input_schema"], signature):
                documented.add(name)
            app.server.add_tool(_proxied(name, tool["description"], sent))
    assert documented == {
        "lightcraft_cmd_library_forgetLocal",
        "lightcraft_cmd_mask_importEffects",
        "lightcraft_cmd_metadata_reverseGeocode",
        "lightcraft_cmd_photo_autoTagTracklog",
        "lightcraft_cmd_preset_import",
        "pdfcraft_doc_bates_multi",
    }
    async with Client(app.server) as client:
        for tool in await client.list_tools():
            if tool.name in documented or not tool.name.startswith("lightcraft_"):
                continue
            with pytest.raises(ToolError, match="DRY_RUN_UNDOCUMENTED"):
                await client.call_tool(tool.name, {"dryRun": True})
        assert sent == []
        await client.call_tool("lightcraft_cmd_preset_import", {"dryRun": True})
        await client.call_tool(
            "lightcraft_command_run",
            {"id": "preset.import", "params": {"dryRun": True}},
        )
    assert sent == ["lightcraft_cmd_preset_import", "lightcraft_command_run"]


def _text(key: str, value: Any) -> str:
    return json.dumps({key: value})


def _proxied(name: str, description: str, sent: list[str]) -> Any:
    from fastmcp.tools import Tool, ToolResult

    class Own(Tool):
        async def run(self, arguments: dict[str, Any]) -> ToolResult:
            sent.append(self.name)
            return ToolResult(content="ok")

    return Own(name=name, description=description, parameters=OPEN)


# spec: CONN-CRAFT-SUITE-API-APPS-R025
def test_the_served_connector_checks_before_the_approval(monkeypatch) -> None:
    monkeypatch.setenv("PATH", "/nonexistent")
    _, server = build_server("craft_suite_api", command_args=[])
    order = [type(entry).__name__ for entry in server.middleware]
    assert order.index("DryRunGuard") < order.index("ToolContextMiddleware")


# spec: CONN-CRAFT-SUITE-API-APPS-R027
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R027")
@pytest.mark.parametrize("value", ["true", 1, None, "yes", [True]])
async def test_a_dry_run_the_app_would_not_read_as_one_is_refused(value) -> None:
    app = App()
    for name, arguments in (
        ("photocraft_cmd_file_relink", {"folder": "a", "dryRun": value}),
        ("photocraft_command_run", {"id": "file.relink", "params": {"dryRun": value}}),
    ):
        with pytest.raises(ToolError, match="DRY_RUN_NOT_GUARANTEED.*value true"):
            await app.call(name, **arguments)
    assert app.calls == []
    await app.call("photocraft_cmd_file_relink", folder="a", dryRun=False)
    assert len(app.calls) == 1


# spec: CONN-CRAFT-SUITE-API-APPS-R027
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R027")
async def test_a_command_that_acts_during_its_dry_run_is_refused() -> None:
    app = App()
    for name, arguments in (
        ("photocraft_cmd_file_print", {"dryRun": True}),
        ("photocraft_command_run", {"id": "file.print", "params": {"dryRun": True}}),
    ):
        with pytest.raises(ToolError, match="DRY_RUN_NOT_GUARANTEED.*print event"):
            await app.call(name, **arguments)
    assert app.calls == []
