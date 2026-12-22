"""The class of every command and tool of the suite apps (CONN-CRAFT-SUITE-API-APPS-R026).

``command_classes.json`` is the one table. Per app it lists what is a ``read``,
what is a ``write`` to the open document or the session, what is
``destructive``, and what is classed by its arguments (``by_call``). The class
says what the command does, not what the app's own metadata claims. A command
the table does not name is destructive, and so is a call whose arguments do not
settle its class.

The value of a destructive entry lists its consequences; ``null`` means that
they cannot be named (free code, input into a window), which counts as every
consequence.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

from .command_class_rules import (
    DESTRUCTIVE,
    PATH_ARGS,
    READ,
    RULES,
    WRITE,
    Facts,
    given,
)

__all__ = [
    "COMMANDS",
    "DESTRUCTIVE",
    "PATH_ARGS",
    "READ",
    "TOOLS",
    "UNSAVED_STATE",
    "WRITE",
    "Facts",
    "Verdict",
    "class_table",
    "classify",
    "declared",
    "unclassified",
]

#: The two sections of an app: its registry commands and its own MCP tools.
COMMANDS, TOOLS = "commands", "tools"
_ORDER = (READ, WRITE, DESTRUCTIVE)
#: Arguments of a batch that hold its steps, and of a step or a dispatch call.
_STEPS, _NAMES = ("commands", "steps", "calls"), ("command", "id")
_FREE_CODE = ("script", "code")
#: How the apps with a per-call open or new tell about unsaved work: the
#: command to ask and where its answer has the flag.
UNSAVED_STATE: dict[str, tuple[str, tuple[str, ...]]] = {
    "effectcraft": ("project.summary", ("dirty",)),
    "soundcraft": ("session.inspect", ("dirty",)),
    "texturecraft": ("project.inspect", ("modified",)),
    "materialcraft": ("session.inspect", ("package", "modified")),
}


@dataclass(frozen=True)
class Verdict:
    """The class of one call; ``consequences`` is ``None`` when unnamed."""

    effect: str
    consequences: tuple[str, ...] | None = ()


_UNSETTLED = Verdict(DESTRUCTIVE, None)
_NO_FACTS = Facts()


@cache
def class_table() -> dict[str, Any]:
    """The packaged table, by app and section."""
    path = Path(__file__).with_name("command_classes.json")
    return json.loads(path.read_text(encoding="utf-8"))


@cache
def _index(app: str, section: str) -> dict[str, Any]:
    entries = class_table().get(app, {}).get(section, {})
    index: dict[str, Any] = {name: Verdict(READ) for name in entries.get(READ, ())}
    index |= {name: Verdict(WRITE) for name in entries.get(WRITE, ())}
    for name, named in entries.get(DESTRUCTIVE, {}).items():
        index[name] = Verdict(DESTRUCTIVE, None if named is None else tuple(named))
    return index | entries.get("by_call", {})


def _can_have(rule: Mapping[str, Any]) -> tuple[str, ...] | None:
    """Every consequence a call under ``rule`` can have."""
    named = None if rule["rule"] == "inner" else rule.get("consequences", ())
    return None if named is None else tuple(named)


def declared(app: str, name: str, section: str = COMMANDS) -> Verdict:
    """The class without looking at a call: by call means destructive."""
    entry = _index(app, section).get(name, _UNSETTLED)
    if isinstance(entry, Verdict):
        return entry
    return Verdict(DESTRUCTIVE, _can_have(entry))


def unclassified(app: str, names: Iterable[str], section: str = COMMANDS) -> list[str]:
    """The names the table has no class for; each of them is destructive."""
    return sorted(set(names) - set(_index(app, section)))


def _step(app: str, step: Any, facts: Facts) -> Verdict:
    """The class of one step: ``{command|id, params}``."""
    if not isinstance(step, Mapping):
        return _UNSETTLED
    names = {str(step[key]) for key in _NAMES if step.get(key)}
    params = step.get("params") or {}
    if isinstance(params, str):
        try:
            params = json.loads(params)
        except ValueError:
            return _UNSETTLED
    if len(names) != 1 or not isinstance(params, Mapping):
        return _UNSETTLED
    return classify(app, names.pop(), params, facts=facts)


def _highest(verdicts: list[Verdict]) -> Verdict:
    """The class of a batch: its highest one, with every consequence in it."""
    effect = max((v.effect for v in verdicts), key=_ORDER.index)
    if any(v.consequences is None for v in verdicts):
        return Verdict(effect, None)
    named = {name for v in verdicts for name in v.consequences or ()}
    return Verdict(effect, tuple(sorted(named)))


def _inner(app: str, args: Mapping[str, Any], facts: Facts) -> Verdict:
    """The class of the commands a dispatch or batch call carries."""
    if any(given(args.get(name)) for name in _FREE_CODE):
        return _UNSETTLED
    lists = [args[name] for name in _STEPS if name in args]
    if not lists:
        return _step(app, args, facts)
    if len(lists) != 1 or not isinstance(lists[0], list) or not lists[0]:
        return _UNSETTLED
    return _highest([_step(app, step, facts) for step in lists[0]])


def classify(
    app: str,
    name: str,
    arguments: Mapping[str, Any],
    *,
    facts: Facts = _NO_FACTS,
    section: str = COMMANDS,
) -> Verdict:
    """The class of one call of a command or of one of the app's own tools."""
    entry = _index(app, section).get(name, _UNSETTLED)
    if isinstance(entry, Verdict):
        return entry
    if entry["rule"] == "inner":
        return _inner(app, arguments, facts)
    effect = RULES[entry["rule"]](entry, arguments, facts)
    return Verdict(effect, _can_have(entry) if effect == DESTRUCTIVE else ())
