"""CONN-CRAFT-SUITE-API-APPS-R026: every command and tool has one class."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastmcp import FastMCP
from scion_sdk.surface_contracts import load_surface

from craft_suite_api import app_command_tool
from craft_suite_api.app_call_class import classify_call, is_new_target
from craft_suite_api.app_class_transform import ClassedAppTools
from craft_suite_api.app_command_build import build_command_tools
from craft_suite_api.app_dispatch import DISPATCH
from craft_suite_api.command_classes import (
    DESTRUCTIVE,
    READ,
    TOOLS,
    UNSAVED_STATE,
    WRITE,
    Facts,
    Verdict,
    class_table,
    classify,
    declared,
)
from craft_suite_api.upstreams import APPS, NAMESPACES

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R026")

SNAPSHOTS = Path(__file__).parent.parent / "content" / "snapshots"
CONSEQUENCES = {
    *("money", "credentials", "access", "outsiders", "release"),
    *("delete", "merge", "publish", "mass_send", "settings"),
}
NEW = Facts(new_target=lambda _path: True)


def _own_tools(app: str) -> set[str]:
    snapshot = json.loads((SNAPSHOTS / f"{app}.tools.json").read_text("utf-8"))
    return {tool["name"] for tool in snapshot["tools"]}


# spec: CONN-CRAFT-SUITE-API-APPS-R026
@pytest.mark.parametrize("app", APPS)
def test_every_own_tool_of_an_app_stands_in_the_table_once(app) -> None:
    entries = class_table()[app][TOOLS]
    named = [name for group in entries.values() for name in group]
    assert len(named) == len(set(named))
    assert set(named) == _own_tools(app)


def _sections() -> list[tuple[str, str, dict]]:
    return [
        (app, section, entries)
        for app, sections in class_table().items()
        for section, entries in sections.items()
    ]


def test_the_table_names_each_app_and_each_entry_once() -> None:
    assert set(class_table()) == set(APPS)
    for app, section, entries in _sections():
        named = [name for group in entries.values() for name in group]
        assert len(named) == len(set(named)), (app, section)


def test_the_table_names_only_known_consequences() -> None:
    for app, _section, entries in _sections():
        lists = [found for found in entries[DESTRUCTIVE].values() if found is not None]
        assert {name for found in lists for name in found} <= CONSEQUENCES, app


def test_every_rule_can_be_evaluated() -> None:
    rules = [
        (app, section, name, rule)
        for app, section, entries in _sections()
        for name, rule in entries["by_call"].items()
    ]
    for app, section, name, rule in rules:
        effect = classify(app, name, {}, section=section).effect
        assert effect in (READ, WRITE, DESTRUCTIVE)
        assert rule["rule"] != "unsaved" or app in UNSAVED_STATE


def test_what_nobody_classified_is_destructive() -> None:
    unknown = Verdict(DESTRUCTIVE, None)
    assert declared("wordcraft", "file.brandNew") == unknown
    assert classify("wordcraft", "file.brandNew", {}) == unknown
    assert classify("no-such-app", "file.save", {}) == unknown
    assert declared("photocraft", "brand_new", TOOLS) == unknown


@pytest.mark.parametrize(
    ("app", "command", "effect"),
    [
        ("wordcraft", "review.wordCount", READ),
        ("wordcraft", "para.style", WRITE),
        ("photocraft", "edit.undo", WRITE),
        # Named like a harmless edit, and its handler deletes the font file.
        ("wordcraft", "font.remove", DESTRUCTIVE),
        # Marked as changing nothing by the app, and it plays recorded actions.
        ("photocraft", "actions.conditional", DESTRUCTIVE),
        ("designcraft", "book.syncStyles", DESTRUCTIVE),
        ("filmcraft", "clip.updateMetadata", DESTRUCTIVE),
        ("wordcraft", "file.encrypt", DESTRUCTIVE),
        ("mailcraft", "compose.send", DESTRUCTIVE),
        ("gridcraft", "python.set", DESTRUCTIVE),
        # These run whatever command, script or preset came last.
        ("figcraft", "edit.repeat", DESTRUCTIVE),
        ("wordcraft", "edit.repeat", DESTRUCTIVE),
        ("effectcraft", "window.scriptPanel", DESTRUCTIVE),
        ("pdfcraft", "form.prepare", DESTRUCTIVE),
        ("figcraft", "widget.click", DESTRUCTIVE),
        # It turns on a preference of the app through a second command.
        ("filmcraft", "audio.toggleScrubbing", DESTRUCTIVE),
    ],
)
def test_the_class_says_what_the_command_does(app, command, effect) -> None:
    assert classify(app, command, {}).effect == effect


def test_make_offline_is_destructive_only_when_it_deletes_the_files() -> None:
    def verdict(arguments):
        return classify("filmcraft", "media.makeOffline", arguments)

    assert verdict({"ids": [1]}).effect == WRITE
    assert verdict({"deleteFiles": False}).effect == WRITE
    for value in (True, "true", 1, "no"):
        assert verdict({"deleteFiles": value}) == Verdict(DESTRUCTIVE, ("delete",))


def test_a_preset_from_a_file_is_free_code() -> None:
    unsettled = Verdict(DESTRUCTIVE, None)
    preset = classify("effectcraft", "anim.applyPreset", {"preset": "Fade In"})
    assert preset.effect == WRITE
    assert classify("effectcraft", "anim.applyPreset", {"path": "x"}) == unsettled


def test_a_step_of_a_tutorial_that_runs_commands_needs_an_approval() -> None:
    assert classify("effectcraft", "learn.step", {"action": "next"}).effect == WRITE
    assert classify("effectcraft", "learn.step", {"action": "showMe"}).effect == (
        DESTRUCTIVE
    )


def test_a_batch_over_files_is_judged_by_its_output_folder() -> None:
    batch = "file.automate.lensCorrection"
    args = {"input": "in", "output": "out"}
    old = Facts()
    assert classify("photocraft", batch, args, facts=NEW).effect == WRITE
    assert classify("photocraft", batch, args, facts=old).effect == DESTRUCTIVE


def test_an_export_is_a_write_only_to_a_new_file() -> None:
    def effect(arguments, facts=NEW, command="document.export", app="vectorcraft"):
        return classify(app, command, arguments, facts=facts).effect

    assert effect({"path": "a.svg"}) == WRITE
    assert effect({"path": "a.svg"}, Facts()) == DESTRUCTIVE
    assert effect({"path": {"$ref": "x"}}) == DESTRUCTIVE
    # Without a path the export answers its bytes; a save writes the open file.
    assert effect({}, Facts()) == WRITE
    assert effect({}, command="file.save", app="wordcraft") == DESTRUCTIVE
    assert effect({"path": "a"}, command="file.save", app="wordcraft") == WRITE
    # A tool whose `path` is a place in the document has its own path argument.
    tree = {"doc": 1, "path": [2]}
    for given, wanted in ((tree, READ), (tree | {"out": "b.json"}, WRITE)):
        found = classify("pdfcraft", "bookmark_export", given, facts=NEW, section=TOOLS)
        assert found.effect == wanted
    # A program the caller names would run.
    video = {"path": "a.mp4", "ffmpeg": "/usr/bin/x"}
    assert effect(video, command="file.export_video", app="anicraft") == DESTRUCTIVE


def test_a_dispatch_or_batch_call_has_the_highest_class_inside_it() -> None:
    def verdict(arguments, name="batch", app="wordcraft"):
        return classify(app, name, arguments, facts=NEW, section=TOOLS)

    read = {"command": "review.wordCount"}
    write = {"command": "para.style", "params": {"name": "Body"}}
    remove = {"command": "font.remove"}
    assert verdict({"commands": [read]}).effect == READ
    assert verdict({"commands": [read, write]}).effect == WRITE
    assert verdict({"commands": [read, remove, write]}).effect == DESTRUCTIVE
    assert verdict(write, "execute").effect == WRITE
    assert verdict({**write, "params": '{"name": "Body"}'}, "execute").effect == WRITE
    unsettled = Verdict(DESTRUCTIVE, None)
    for broken in (
        {},
        {"commands": []},
        {"commands": "review.wordCount"},
        {"commands": ["review.wordCount"]},
        {"commands": [read], "script": "free code"},
        {"commands": [read], "steps": [read]},
        {"commands": [{**read, "id": "font.remove"}]},
        {"commands": [{**write, "params": "not JSON"}]},
        {"commands": [{"command": "not.known"}]},
    ):
        assert verdict(broken) == unsettled, broken


def test_the_undo_group_command_has_the_class_of_its_steps() -> None:
    steps = [{"command": "file.save", "params": {"path": "a"}}]
    batch = {"commands": steps}
    assert classify("vectorcraft", "command.batch", batch).effect == DESTRUCTIVE
    assert classify("vectorcraft", "command.batch", batch, facts=NEW).effect == WRITE


def test_a_new_target_is_inside_the_folder_and_not_there_yet(tmp_path) -> None:
    folder = tmp_path / "work"
    (folder / "full").mkdir(parents=True)
    (folder / "empty").mkdir()
    (folder / "full" / "page.png").write_text("x")
    (tmp_path / "outside").mkdir()
    (folder / "link").symlink_to(tmp_path / "outside")
    for new in ("a.png", "sub/a.png", "empty", "full/pages.png", str(folder / "b")):
        assert is_new_target(new, folder), new
    for taken in (
        "full/page.png",
        # The app would add an extension or a companion file.
        "full/page",
        "full/page.svg",
        "full",
        ".",
        "../a.png",
        "sub/../../a.png",
        "link/a.png",
        "full/page.png/a",
        str(tmp_path / "a.png"),
        "bad\0name",
    ):
        assert not is_new_target(taken, folder), taken


@pytest.fixture
def exchange(monkeypatch, tmp_path):
    """The exchange of a server whose working folder is ``tmp_path``."""
    settings = SimpleNamespace(staging_root=tmp_path)
    runtime = SimpleNamespace(settings=settings)
    monkeypatch.setattr(app_command_tool, "_EXCHANGE_RUNTIME", runtime)
    return tmp_path


async def test_a_live_export_is_judged_by_where_it_lands(exchange) -> None:
    meta = {"scion/run": "r1"}
    run = exchange / "out" / "wordcraft" / "r1"
    run.mkdir(parents=True)

    async def effect(path, run_meta=meta):
        verdict = await classify_call(
            "wordcraft", "file.exportPdf", {"path": path}, meta=run_meta
        )
        return verdict.effect

    assert await effect("a.pdf") == WRITE
    (run / "a.pdf").write_text("x")
    assert await effect("a.pdf") == DESTRUCTIVE
    # Another call without a run of its own gets a fresh folder.
    assert await effect("a.pdf", None) == WRITE
    assert await effect(str(run / "b.pdf")) == WRITE
    assert await effect("/etc/b.pdf") == DESTRUCTIVE
    # Not a file name, so the exchange does not move it into the run.
    assert await effect("somewhere") == DESTRUCTIVE
    assert await effect("a.pdf", {"scion/run": "../x"}) == DESTRUCTIVE


async def test_without_a_working_folder_every_export_needs_approval(
    monkeypatch,
) -> None:
    monkeypatch.setattr(app_command_tool, "_EXCHANGE_RUNTIME", None)
    verdict = await classify_call("wordcraft", "file.exportPdf", {"path": "a.pdf"})
    assert verdict.effect == DESTRUCTIVE


@pytest.mark.parametrize("app", sorted(UNSAVED_STATE))
async def test_opening_is_free_only_when_nothing_is_unsaved(exchange, app) -> None:
    server = FastMCP("fixture")
    answer: dict = {}
    asked = []

    @server.tool(name=f"{app}_{DISPATCH[app].run_tool}")
    def run(id: str = "", command: str = "", params: dict | None = None) -> str:
        asked.append(id or command)
        return json.dumps(answer)

    command, field = UNSAVED_STATE[app]
    opening = "session.open" if app == "soundcraft" else "file.open"

    async def effect(value):
        answer.clear()
        answer.update(
            {field[0]: value} if len(field) == 1 else {field[0]: {field[1]: value}}
        )
        verdict = await classify_call(app, opening, {"path": "x"}, server=server)
        return verdict.effect

    assert await effect(False) == WRITE
    for unsettled in (True, None, "false", 0):
        assert await effect(unsettled) == DESTRUCTIVE
    assert set(asked) == {command}
    answer.clear()
    asked.clear()
    nothing_there = FastMCP("empty")
    verdict = await classify_call(app, opening, {}, server=nothing_there)
    assert verdict.effect == DESTRUCTIVE
    # The app is not asked when the answer cannot change the class.
    assert (await classify_call(app, "not.known", {}, server=server)).effect
    assert asked == []


def test_a_command_tool_carries_the_hints_of_its_class(caplog) -> None:
    entries = [
        {"id": "review.wordCount", "mutates": True},
        {"id": "para.style"},
        # What the app says about itself does not decide.
        {"id": "font.remove", "mutates": False},
        {"id": "file.exportPdf", "mutates": False},
        {"id": "brand.new", "mutates": False},
    ]
    tools = build_command_tools(
        "wordcraft", DISPATCH["wordcraft"], entries=entries, run_schema={}
    )
    hints = [
        (t.annotations.read_only_hint, t.annotations.destructive_hint) for t in tools
    ]
    assert hints == [(True, False), (False, False), *[(False, True)] * 3]
    # The command nobody classified is named, and only that one.
    (warning,) = [r.getMessage() for r in caplog.records if r.levelname == "WARNING"]
    assert warning.startswith("COMMAND_UNCLASSIFIED: wordcraft")
    assert warning.endswith("an approval: brand.new")


async def test_an_own_tool_of_an_app_carries_the_hints_of_its_class() -> None:
    server = FastMCP("fixture")
    names = {
        "photocraft_doc_inspect": (True, False),
        "photocraft_doc_place": (False, False),
        "photocraft_doc_save": (False, True),
        "craftanything_core_text_read": (True, False),
        "craftanything_core_brief_write": (False, False),
        "photocraft_brand_new": (False, True),
    }
    for name in (*names, "photocraft_cmd_edit_undo", "other_tool"):
        server.tool(name=name)(lambda: "ok")
    server.add_transform(ClassedAppTools(("photocraft", "craft-anything")))
    listed = {tool.name: tool.annotations for tool in await server.list_tools()}
    for name, hints in names.items():
        one = (await server.get_tool(name)).annotations
        for found in (listed[name], one):
            assert (found.read_only_hint, found.destructive_hint) == hints, name
    assert listed["photocraft_cmd_edit_undo"] is None
    assert listed["other_tool"] is None


def test_the_declared_surface_has_the_effects_of_the_table() -> None:
    apps = {NAMESPACES.get(app, app): app for app in APPS}
    checked = 0
    for tool in load_surface("craft_suite_api").upstream_tools:
        app = apps[tool.upstream]
        if tool.tool in _own_tools(app):
            verdict = declared(app, tool.tool, TOOLS)
            assert tool.destructive == (verdict.effect == DESTRUCTIVE), tool.name
            checked += 1
    assert checked > 100
