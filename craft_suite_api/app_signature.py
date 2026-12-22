"""Scanning an app's documented ``{key?: ...}`` signatures (R019).

The apps document their parameters in prose inside one brace-delimited
signature. ``_Segmenter`` scans it one character at a time and collects the
top-level segments; ``signature_properties`` names each documented parameter.
"""

from __future__ import annotations

import json
import re
from typing import Any

__all__ = ["documented_spellings", "signature_properties", "top_level_segments"]

#: The names a dry run takes in the apps' documentation.
_DRY_RUN = re.compile(r"(?<![A-Za-z0-9_])(dryRun|dry_run)(?![A-Za-z0-9_])")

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


def documented_spellings(documentation: Any) -> tuple[str, ...]:
    """The dry-run parameter names in an app's documentation of one command (R025)."""
    return tuple(sorted(set(_DRY_RUN.findall(json.dumps(documentation, default=str)))))
