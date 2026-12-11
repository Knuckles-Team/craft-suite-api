"""The prose type vocabulary of the apps' documented parameters (R019).

The apps document their parameter types in prose (``px``, ``bool``,
``straight|elbow|curved``). This module is the leaf of the derivation: the
word-to-JSON-Schema table, the words that keep a choice open, and the small
readers (:func:`_literal`, :func:`_choices`, :func:`_word_type`) the
fragment derivation in :mod:`craft_suite_api.app_param_fragments` composes.
"""

from __future__ import annotations

import json
import re
from typing import Any

#: Prose type words the apps use, mapped to JSON Schema types.
_TYPE_WORDS = {
    "bool": "boolean",
    "boolean": "boolean",
    "str": "string",
    "string": "string",
    "text": "string",
    "path": "string",
    "url": "string",
    "hex": "string",
    "color": "string",
    "colour": "string",
    "int": "integer",
    "integer": "integer",
    "uint": "integer",
    "index": "integer",
    "count": "integer",
    "number": "number",
    "num": "number",
    "float": "number",
    "px": "number",
    "pt": "number",
    "pts": "number",
    "deg": "number",
    "degrees": "number",
    "ppi": "number",
    "dpi": "number",
    "ms": "number",
    "s": "number",
    "seconds": "number",
    "frames": "number",
    "percent": "number",
    "%": "number",
    "mm": "number",
    "u8": "integer",
    "u16": "integer",
    "u32": "integer",
    "u64": "integer",
    "i32": "integer",
    "i64": "integer",
    "usize": "integer",
    "f32": "number",
    "f64": "number",
    "double": "number",
}
#: Words that name a type, never an enum member; a choice that holds one is
#: a type union and stays open.
_OPEN_WORDS = frozenset(_TYPE_WORDS) | {
    "id",
    "ids",
    "name",
    "names",
    "ref",
    "handle",
    "object",
    "array",
    "list",
    "null",
    "any",
    "value",
    "json",
    "base64",
}
_IDENT = re.compile(r"^[A-Za-z][A-Za-z0-9_\-]*$")


def _literal(text: str) -> Any:
    try:
        return json.loads(text)
    except ValueError:
        return None


def _open_member(member: str) -> bool:
    return not _IDENT.match(member) or member.lower() in _OPEN_WORDS


def _choices(expr: str) -> list[str] | None:
    """The enum members of ``a|b|c`` or ``"a"|"b"``; ``None`` for a union."""
    if "…" in expr or "..." in expr:
        return None
    inner = expr
    if len(expr) >= 2 and expr[0] == expr[-1] == '"' and expr.count('"') == 2:
        inner = expr[1:-1]
    members = [part.strip().strip('"') for part in inner.split("|")]
    if len(members) < 2 or any(_open_member(m) for m in members):
        return None
    return members


def _word_type(expr: str) -> dict[str, Any]:
    word = expr.split()[0].strip('",').lower()
    if word in ("true", "false"):
        return {"type": "boolean"}
    if word in _TYPE_WORDS and len(expr.split()) <= 2 and "|" not in expr:
        return {"type": _TYPE_WORDS[word]}
    return {}


def fits_value(kind: str, value: Any) -> bool:
    """Whether ``value`` is an instance of JSON Schema type ``kind``."""
    if kind == "boolean":
        return isinstance(value, bool)
    if kind == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == "number":
        return isinstance(value, int | float) and not isinstance(value, bool)
    if kind == "string":
        return isinstance(value, str)
    return False
