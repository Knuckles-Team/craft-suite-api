"""Render the prompt packs of one app (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005).

A pure function to JSON text, one prompt per functionality, reusing the key
set of ``artcraft_specialist.json`` plus ``requires_namespace``. Each prompt
tells the model to activate the namespace first and names only tools the
snapshot lists.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping

from craft_suite_api.approval import APPROVAL_TOOLS, EFFECT_PHRASE, approval_effect
from craft_suite_api.content_gen.errors import (
    CONTENT_PROMPT_TOOL_UNKNOWN,
    ContentError,
)
from craft_suite_api.content_gen.sources import AppSource, ToolSnapshot


def _check_tools(app: str, tools, snapshot: ToolSnapshot) -> None:
    known = snapshot.names()
    for tool in tools:
        if tool not in known:
            raise ContentError(
                CONTENT_PROMPT_TOOL_UNKNOWN,
                f"{app}: functionality names tool {tool!r} not in the snapshot",
            )


#: The tools that run any command by id, so a save, export or script can go through them.
_DISPATCH_NAMES = re.compile(
    r"^(?:execute|execute_command|batch|command_run|command_batch|run_command|"
    r"anicraft_run|figcraft_run_command)$"
)


def gated_tools(ns: str, names: list[str], text: str) -> list[str]:
    """The tools that wait for approval which a prompt lists or tells the agent to call."""
    gated = [name for name in names if approval_effect(name)]
    for name in sorted(APPROVAL_TOOLS):
        bare = name.removeprefix(f"{ns}_")
        if name.startswith(f"{ns}_") and name not in gated:
            if re.search(rf"(?<![A-Za-z0-9_]){re.escape(bare)}(?![A-Za-z0-9_])", text):
                gated.append(name)
    return gated


def approval_paragraph(ns: str, names: list[str], gated: list[str]) -> str:
    """What the prompt changes, what it shows first and what waits for approval."""
    head = (
        "Changes and approval: Creating and editing in the working copy runs "
        "freely and changes nothing outside it."
    )
    dispatch = any(_DISPATCH_NAMES.match(n.removeprefix(f"{ns}_")) for n in names)
    if not gated and not dispatch:
        return (
            f"{head} This prompt only reads or edits the open document; it sends, "
            "publishes, deletes, pays and runs no script."
        )
    parts = []
    for effect, phrase in EFFECT_PHRASE.items():
        tools = [f"`{t}`" for t in gated if approval_effect(t) == effect]
        if tools:
            parts.append(f"{phrase} ({', '.join(tools)})")
    text = (
        f"{head} Before overwriting the original, exporting over an existing file, "
        "sending or running a script it shows the person what will happen (the "
        "target, the content and the effect) and waits for their approval"
    )
    if parts:
        text += ": " + "; ".join(parts)
    text += ". "
    if dispatch:
        text += (
            "A command run by id through the generic command tools follows the "
            "same rule: a save, export, send or script command waits for approval "
            "like the dedicated tool. "
        )
    return (
        text
        + "Sending, publishing, deleting, paying and running commands never proceed without it."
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
    gated = gated_tools(ns, namespaced, directive)
    directive += (
        "Report a refusal payload when a tool refuses; never retry past a refusal. "
        + approval_paragraph(ns, namespaced, gated)
    )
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
        "agent": _agent(app, functionality.name, namespaced, gated),
    }


#: Tools an app prompt names in its agent definition. The engine caps the
#: composed pack ontology at 2 MiB and the SDK renders every declared tool
#: of every prompt into it, so the agent names the leading tools of the
#: walk; the directive of the prompt still lists every tool in order.
AGENT_TOOLS = 3


def _agent(
    app: str, name: str, tools: list[str], gated: list[str]
) -> dict[str, object]:
    """The agent definition of the connector-surface standard for one prompt."""
    tools = tools[:AGENT_TOOLS]
    use_case = name.replace("_", " ")
    return {
        "kind": "operator",
        "tools": tools,
        "skills": [app],
        "data": {"reads": ["app-documents"], "writes": ["app-documents"]},
        "guardrails": {
            "approval_required": sorted(gated),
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
