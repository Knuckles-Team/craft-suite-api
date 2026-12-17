"""Agent rows: each served agent prompt has exactly one requirement row, and its row matches the prompt."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

# spec: CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R016, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R017, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R018, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R019, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R020, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R021, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R022, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R023, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R024, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R025, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R026, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R027, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R028, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R029, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R030, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R031, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R032, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R033, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R034, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R035, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R036, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R037, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R038, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R039, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R040, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R041, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R042, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R043, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R044, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R045, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R046, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R047, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R048, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R049, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R050, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R051, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R052, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R053, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R054, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R055, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R056, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R057, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R058, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R059, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R060, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R061, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R062, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R063, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R064, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R065, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R066, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R067, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R068, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R069, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R070, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R071, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R072, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R073, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R074, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R075, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R076, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R077, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R078, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R079, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R080, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R081, CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R082

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = {
    p.stem: json.loads(p.read_text(encoding="utf-8"))
    for p in sorted((ROOT / "craft_suite_api" / "prompts").glob("*.json"))
    if not p.name.startswith("_")
}
ROW_LINE = re.compile(
    r"^\| `([A-Z0-9.-]+)` \|.*?Agent prompt: `([^`\s]+)`.*$", re.MULTILINE
)
TOOL = re.compile(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`")


def _rows() -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    for path in sorted((ROOT / "specs").glob("*/requirements.md")):
        for match in ROW_LINE.finditer(path.read_text(encoding="utf-8")):
            rows.setdefault(match.group(2), []).append(match.group(0))
    return rows


def _section(row: str, label: str, following: tuple[str, ...]) -> str:
    start = row.find(f"{label}:")
    if start < 0:
        return ""
    text = row[start + len(label) + 1 :]
    ends = [text.find(f" {name}:") for name in following if text.find(f" {name}:") >= 0]
    return text[: min(ends)] if ends else text


@pytest.mark.parametrize("prompt", sorted(PROMPTS))
def test_each_served_prompt_has_exactly_one_row(prompt: str) -> None:
    assert len(_rows().get(prompt, [])) == 1


def test_every_agent_row_names_a_served_prompt() -> None:
    assert sorted(set(_rows()) - set(PROMPTS)) == []


@pytest.mark.parametrize("prompt", sorted(PROMPTS))
def test_the_row_names_only_tools_the_prompt_has(prompt: str) -> None:
    row = _rows()[prompt][0]
    named = set(
        TOOL.findall(
            _section(row, "Uses", ("May change",))
            + _section(row, "May change", ("Waits for approval",))
        )
    )
    named |= set(TOOL.findall(_section(row, "Waits for approval", ("Refuses",))))
    assert named <= set(PROMPTS[prompt]["agent"]["tools"])


@pytest.mark.parametrize("prompt", sorted(PROMPTS))
def test_the_row_waits_for_every_tool_the_prompt_holds_for_approval(
    prompt: str,
) -> None:
    agent = PROMPTS[prompt]["agent"]
    held = {
        t
        for t in agent["tools"]
        if any(
            t in rule.split() or t in re.findall(r"[a-z][a-z0-9_]+", rule)
            for rule in agent["guardrails"].get("approval_required", [])
        )
    }
    waits = _section(_rows()[prompt][0], "Waits for approval", ("Refuses",))
    assert {t for t in held if t not in waits} == set()
