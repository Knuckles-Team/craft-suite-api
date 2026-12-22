"""How a call is classed by its arguments (CONN-CRAFT-SUITE-API-APPS-R026).

Each function reads one kind of ``by_call`` entry of ``command_classes.json``.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

__all__ = [
    "DESTRUCTIVE",
    "PATH_ARGS",
    "READ",
    "RULES",
    "WRITE",
    "Facts",
    "given",
]

READ, WRITE, DESTRUCTIVE = "read", "write", "destructive"
#: Arguments of an exporting or saving command that name what it writes.
PATH_ARGS = frozenset(
    {
        *("path", "out", "output", "outputPath", "outPath", "file", "trace"),
        *("dir", "out_dir", "outDir", "outputDir", "folder"),
    }
)


@dataclass(frozen=True)
class Facts:
    """What the table cannot know about one call.

    ``new_target`` tells whether a path names something new inside the working
    folder; ``unsaved`` is the open document's state, ``None`` when unknown.
    """

    new_target: Callable[[str], bool] = lambda _path: False
    unsaved: bool | None = None


def given(value: Any) -> bool:
    """Whether the caller set an argument to something."""
    return value not in (None, False, "", [], {})


def _output(rule: Mapping[str, Any], args: Mapping[str, Any], facts: Facts) -> str:
    """A new file in the working folder is a write; anything else is not."""
    if any(given(args.get(name)) for name in rule.get("refuse", ())):
        return DESTRUCTIVE
    names = rule.get("paths", PATH_ARGS)
    targets = [value for name, value in args.items() if name in names and given(value)]
    if not targets:
        return rule["without_path"]
    new = all(isinstance(value, str) and facts.new_target(value) for value in targets)
    return WRITE if new else DESTRUCTIVE


def _flag(rule: Mapping[str, Any], args: Mapping[str, Any], _facts: Facts) -> str:
    """Destructive as soon as one of the named arguments is given."""
    named = any(
        args.get(name) is not None and args.get(name) is not False
        for name in rule["names"]
    )
    return DESTRUCTIVE if named else rule.get("otherwise", WRITE)


def _argument(rule: Mapping[str, Any], args: Mapping[str, Any], _facts: Facts) -> str:
    """By the value of one argument; an unlisted value is destructive."""
    value = args.get(rule["name"], rule["default"])
    if value in rule.get(READ, ()):
        return READ
    return WRITE if value in rule.get(WRITE, ()) else DESTRUCTIVE


def _unsaved(_rule: Mapping[str, Any], _args: Mapping[str, Any], facts: Facts) -> str:
    """Replacing the open document: free only when nothing is unsaved."""
    return WRITE if facts.unsaved is False else DESTRUCTIVE


#: What each rule of the table does with a call: ``(rule, arguments, facts) -> effect``.
RULES = {
    "argument": _argument,
    "flag": _flag,
    "output": _output,
    "unsaved": _unsaved,
}
