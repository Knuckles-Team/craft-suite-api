"""Render the prompt packs of one app (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005).

A pure function to JSON text, one prompt per functionality, reusing the key
set of ``artcraft_specialist.json`` plus ``requires_namespace``. Each prompt
tells the model to activate the namespace first and names only tools the
snapshot lists.
"""

from __future__ import annotations

import json
from collections.abc import Mapping

from craft_suite_api.content_gen.errors import (
    CONTENT_PROMPT_TOOL_UNKNOWN,
    ContentError,
)
from craft_suite_api.content_gen.sources import AppSource, ToolSnapshot
from craft_suite_api.surface.app_effects import REVIEWS
from craft_suite_api.surface.upstream import UPSTREAM_TOOLS

#: The app tools that ask: marked by their app, or not documented as a read.
DESTRUCTIVE = frozenset(
    tool.name
    for tool in UPSTREAM_TOOLS
    if tool.destructive or REVIEWS[tool.name].effect == "destructive"
)


def _approvals(tools: list[str]) -> list[str]:
    """The guardrail lines of the tools that need an approval, in served order."""
    return [f"call {tool}" for tool in tools if tool in DESTRUCTIVE]


def _approval_note(tools: list[str]) -> str:
    """The sentence for a prompt that names such a tool."""
    note = (
        "\n\nEvery destructive tool needs an approval before it runs; ask for it first."
    )
    return note if _approvals(tools) else ""


def _check_tools(app: str, tools, snapshot: ToolSnapshot) -> None:
    known = snapshot.names()
    for tool in tools:
        if tool not in known:
            raise ContentError(
                CONTENT_PROMPT_TOOL_UNKNOWN,
                f"{app}: functionality names tool {tool!r} not in the snapshot",
            )


def _prompt(
    source: AppSource, functionality, snapshot: ToolSnapshot
) -> dict[str, object]:
    app = source.app
    ns = source.served_namespace
    namespaced = [f"{ns}_{tool}" for tool in functionality.tools]
    directive = (
        f"Use only the {app} upstream of the craft-suite-api connector. "
        f"Activate the namespace `{ns}` with registry_activate first; every "
        f"tool below is namespaced {ns}_<tool>. "
    )
    if namespaced:
        directive += (
            "Work through these tools in order: "
            + ", ".join(f"`{name}`" for name in namespaced)
            + ". "
        )
    if functionality.steps:
        directive += (
            "Steps: "
            + " ".join(
                f"({index}) {step}" for index, step in enumerate(functionality.steps, 1)
            )
            + " "
        )
    directive += (
        "Report a refusal payload when a tool refuses; never retry past a refusal."
    )
    directive += _approval_note(namespaced)
    return {
        "task": f"{app}-{functionality.name}".replace("_", "-"),
        "type": "prompt",
        "schema_version": "1.0",
        "prompt_version": "0.1.0",
        "source": "craft-suite-api",
        "description": functionality.description,
        "metadata": {
            "topic": app.title(),
            "tone": "technical and precise",
            "style": f"{app.title()} functionality",
        },
        "identity": {
            "role": f"{app.title()} {functionality.name.replace('_', ' ').title()} Specialist",
            "goal": (
                f"Complete the {functionality.name.replace('_', ' ')} use case of "
                f"{app} using only its snapshot tools."
            ),
            "personality": ["methodical", "provenance-aware"],
        },
        "instructions": {
            "core_directive": directive,
            "quality_checklist": [
                f"the namespace {ns} was activated before the first tool call",
                "every tool named in this prompt exists in the app snapshot",
                "refusals are reported to the operator, never retried silently",
            ],
        },
        "skills": [],
        "tools": namespaced,
        "requires_namespace": ns,
        "agent": _agent(app, functionality.name, namespaced),
    }


#: Tools an app prompt names in its agent definition. The engine caps the
#: composed pack ontology at 2 MiB and the SDK renders every declared tool
#: of every prompt into it, so the agent names the leading tools of the
#: walk; the directive of the prompt still lists every tool in order.
AGENT_TOOLS = 3


def _agent(app: str, name: str, tools: list[str]) -> dict[str, object]:
    """The agent definition of the connector-surface standard for one prompt."""
    all_tools, tools = tools, tools[:AGENT_TOOLS]
    use_case = name.replace("_", " ")
    return {
        "kind": "operator",
        "tools": tools,
        "skills": [app],
        "data": {"reads": ["app-documents"], "writes": ["app-documents"]},
        "guardrails": {
            "approval_required": _approvals(all_tools),
            "never": [
                f"Call a tool outside the {app} snapshot.",
                "Retry a refused call.",
            ],
        },
        "outputs": [f"The finished {use_case} result of {app} with its file paths."],
    }


def render_prompts(source: AppSource, snapshot: ToolSnapshot) -> Mapping[str, str]:
    """``<app>-<functionality>.json`` file names to their JSON text."""
    rendered: dict[str, str] = {}
    for functionality in source.functionalities:
        _check_tools(source.app, functionality.tools, snapshot)
        name = f"{source.app}-{functionality.name}.json"
        rendered[name] = (
            json.dumps(
                _prompt(source, functionality, snapshot),
                indent=2,
                ensure_ascii=True,
            )
            + "\n"
        )
    return rendered


def unassigned_tools(source: AppSource, snapshot: ToolSnapshot) -> list[str]:
    """Snapshot tools no functionality names; a report line, not a failure."""
    named = {
        tool for functionality in source.functionalities for tool in functionality.tools
    }
    return sorted(snapshot.names() - named)
