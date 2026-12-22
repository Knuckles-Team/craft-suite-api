"""Scanning an app's documented ``{key?: ...}`` signatures (R019).

The apps document their parameters in prose inside one brace-delimited
signature. ``_Segmenter`` scans it one character at a time and collects the
top-level segments; ``signature_properties`` names each documented parameter.
"""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping
from typing import Any

__all__ = [
    "documented_spellings",
    "is_dry_run",
    "signature_properties",
    "top_level_segments",
]

#: An apostrophe inside a word opens no quoted text.
_APOSTROPHE = re.compile(r"(?<=\w)'(?=\w)")
#: What joins two ``{...}`` alternatives of one signature.
_ALTERNATIVE = re.compile(r"^\s*(?:\||or\b)\s*(?=\{)")
#: An optional switch in a signature without braces: ``dry_run?: bool``.
_BARE_SWITCH = re.compile(r"(?:^|[;.]\s+)([A-Za-z_]\w*)\?: bool\b")

_KEY = re.compile(r'^\s*"?(?P<key>[A-Za-z_][A-Za-z0-9_]*)"?\s*(?P<opt>\?)?')
_PAIRS = {"{": "}", "[": "]", "(": ")"}


class _Segmenter:
    """Scans a signature one character at a time, collecting top-level segments."""

    def __init__(self) -> None:
        self.depth = 0
        self.quote = ""
        self.segments: list[str] = []
        self.current: list[str] = []
        self.closers: list[str] = []

    def _quoted(self, char: str) -> None:
        self.current.append(char)
        if char == self.quote:
            self.quote = ""

    def _plain(self, char: str) -> None:
        if self.depth == 1 and char == ",":
            self.segments.append("".join(self.current))
            self.current = []
            return
        self.current.append(char)

    def feed(self, char: str) -> bool:
        """Consume one character; ``True`` once the outermost brace closes."""
        if self.quote:
            self._quoted(char)
            return False
        if char in "\"'" and self.depth >= 1:
            self.quote = char
            self.current.append(char)
            return False
        if char in _PAIRS:
            self.depth += 1
            self.closers.append(_PAIRS[char])
            if self.depth == 1:
                return False
        elif self.closers and char == self.closers[-1]:
            self.depth -= 1
            self.closers.pop()
            if self.depth == 0:
                self.segments.append("".join(self.current))
                return True
        self._plain(char)
        return False


def top_level_segments(signature: str) -> list[str]:
    """The comma-separated segments directly inside the outermost ``{...}``."""
    start = signature.find("{")
    if start < 0 or signature[:start].strip():
        return []
    scanner = _Segmenter()
    for char in signature[start:]:
        if scanner.feed(char):
            break
    return scanner.segments


def signature_properties(signature: Any) -> dict[str, dict[str, Any]]:
    """The named parameters of an app's documented ``{key?: ...}`` signature.

    Each parameter keeps its own documentation fragment as its description;
    the value type stays open because the apps document types in prose.
    """
    if not isinstance(signature, str):
        return {}
    props: dict[str, dict[str, Any]] = {}
    for segment in top_level_segments(signature):
        match = _KEY.match(segment)
        if not match:
            continue
        tail = segment[match.end() :].lstrip()
        if tail and tail[0] not in ":=|(,?" and not tail.startswith("→"):
            continue
        key = match["key"]
        if key not in props:
            props[key] = {"description": segment.strip()[:300]}
    return props


def is_dry_run(name: Any) -> bool:
    """Whether ``name`` is a dry run in any spelling."""
    return "dryrun" in re.sub(r"[^a-z]", "", str(name).casefold())


def _schema_names(schema: Any) -> Iterator[str]:
    """Every property name of a JSON schema, at any depth."""
    if isinstance(schema, Mapping):
        properties = schema.get("properties")
        if isinstance(properties, Mapping):
            yield from (str(name) for name in properties)
        schema = list(schema.values())
    if isinstance(schema, list):
        for item in schema:
            yield from _schema_names(item)


def _signature_names(signature: str) -> Iterator[str]:
    """The parameters of a signature: ``{...}``, ``{...} | {...}`` or ``a: ...; b?: bool``."""
    rest = _APOSTROPHE.sub("", signature).strip()
    if not rest.startswith("{"):
        yield from _BARE_SWITCH.findall(rest)
    while rest.startswith("{"):
        scanner = _Segmenter()
        end = next((i for i, char in enumerate(rest) if scanner.feed(char)), len(rest))
        yield from signature_properties(rest[: end + 1])
        rest = _ALTERNATIVE.sub("", rest[end + 1 :], count=1)


def _declared_names(documentation: Any) -> Iterator[str]:
    """The parameters a signature or a JSON schema declares."""
    if isinstance(documentation, str):
        return _signature_names(documentation)
    return _schema_names(documentation)


def documented_spellings(schema: Any, signature: Any = None) -> tuple[str, ...]:
    """The dry-run parameters that a schema or a signature declares (R025).

    A mention in prose, or in the result a signature describes, declares nothing.
    """
    names = {*_declared_names(schema), *_declared_names(signature)}
    return tuple(sorted(filter(is_dry_run, names)))
