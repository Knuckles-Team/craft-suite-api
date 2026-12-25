"""The dry-run parameters that an app documents (CONN-CRAFT-SUITE-API-APPS-R025)."""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping
from typing import Any

from .app_signature import _Segmenter, signature_properties

__all__ = ["documented_spellings", "is_dry_run"]

#: An apostrophe inside a word opens no quoted text.
_APOSTROPHE = re.compile(r"(?<=\w)'(?=\w)")
#: What joins two ``{...}`` alternatives of one signature.
_ALTERNATIVE = re.compile(r"^\s*(?:\||or\b)\s*(?=\{)")
#: An optional switch in a signature without braces: ``dry_run?: bool``.
_BARE_SWITCH = re.compile(r"(?:^|[;.]\s+)([A-Za-z_]\w*)\?: bool\b")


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


def _documented_names(schema: Any, signature: Any) -> set[str]:
    """What the two texts declare; nothing to parse when neither holds the word."""
    if not is_dry_run(f"{schema}{signature}"):
        return set()
    return {*_declared_names(schema), *_declared_names(signature)}


def documented_spellings(schema: Any, signature: Any = None) -> tuple[str, ...]:
    """The dry-run parameters that a schema or a signature declares (R025).

    A mention in prose, or in the result a signature describes, declares nothing.
    """
    return tuple(sorted(filter(is_dry_run, _documented_names(schema, signature))))
