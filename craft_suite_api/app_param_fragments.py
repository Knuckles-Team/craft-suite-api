"""The typed fragment derivation of the apps' prose signatures (R019).

``fragment_schema`` derives a compact JSON schema for one documented
parameter; ``typed_properties`` derives every parameter of one signature.
Only forms read without doubt are typed; anything else stays open, so a
valid call is never refused. The module composes the leaf type vocabulary
(:mod:`craft_suite_api.app_param_types`) with the signature scanner
(:mod:`craft_suite_api.app_signature`).
"""

from __future__ import annotations

import re
from typing import Any

from .app_param_types import _choices, _literal, _word_type, fits_value
from .app_signature import _KEY, top_level_segments

__all__ = ["fragment_schema", "typed_properties"]

_RANGE = re.compile(r"^(?P<lo>-?\d+(?:\.\d+)?)\s*(?:\.\.|–)\s*(?P<hi>-?\d+(?:\.\d+)?)")


def _split_top(text: str, sep: str) -> list[str]:
    """``text`` split on ``sep`` outside quotes and brackets."""
    parts, current, depth, quote = [], [], 0, ""
    for char in text:
        if quote:
            current.append(char)
            if char == quote:
                quote = ""
            continue
        if char in "\"'":
            quote = char
        elif char in "[{(":
            depth += 1
        elif char in "]})":
            depth -= 1
        elif char == sep and depth == 0:
            parts.append("".join(current))
            current = []
            continue
        current.append(char)
    parts.append("".join(current))
    return parts


def _split_tail(segment: str) -> tuple[str, str | None] | None:
    """The type expression and default text of a segment, or ``None`` when open."""
    match = _KEY.match(segment)
    if not match:
        return None
    tail = segment[match.end() :].strip()
    tail = tail.lstrip('"').strip()
    if tail.startswith("?"):
        tail = tail[1:].strip()
    default_text: str | None = None
    if tail.startswith("="):
        default_text = tail[1:].strip()
        expr = ""
    elif tail.startswith(":"):
        expr = tail[1:].strip()
    else:
        return None
    if expr:
        pieces = _split_top(expr, "=")
        if len(pieces) == 2:
            expr, default_text = pieces[0].strip(), pieces[1].strip()
    return expr, default_text


def _expr_spec(expr: str) -> dict[str, Any]:
    """The schema of one type expression; ``{}`` when it cannot be read without doubt."""
    if expr.startswith("["):
        return {"type": "array"}
    if expr.startswith("{"):
        return {"type": "object"}
    if range_match := _RANGE.match(expr):
        lo, hi = float(range_match["lo"]), float(range_match["hi"])
        spec: dict[str, Any] = {"type": "number", "minimum": lo, "maximum": hi}
        if lo.is_integer() and hi.is_integer():
            spec["minimum"], spec["maximum"] = int(lo), int(hi)
        return spec
    if (members := _choices(expr)) is not None:
        return {"type": "string", "enum": members}
    return _word_type(expr) if expr else {}


def _with_default(spec: dict[str, Any], default_text: str) -> dict[str, Any]:
    value = _literal(default_text.split()[0].rstrip(",)"))
    kind = spec.get("type")
    if kind is None and isinstance(value, bool | int | float | str):
        # An untyped parameter with a literal default takes its type.
        kind = (
            "boolean"
            if isinstance(value, bool)
            else ("string" if isinstance(value, str) else "number")
        )
        spec["type"] = kind
    if kind is not None and fits_value(kind, value):
        if "enum" not in spec or value in spec["enum"]:
            spec["default"] = value
    return spec


def fragment_schema(segment: str) -> dict[str, Any]:
    """A compact JSON schema for one documented parameter, or ``{}`` (open).

    Derived from the apps' prose signatures: ``"x":px``, ``"angle":-3600..3600=0``,
    ``"mode":"rgb|gray"="rgb"``, ``flip?: bool``, ``size?: [w,h] pt``,
    ``style?: straight|elbow|curved``. Only forms read without doubt are
    typed; anything else stays open, so a valid call is never refused.
    """
    split = _split_tail(segment)
    if split is None:
        return {}
    expr, default_text = split
    if default_text and "|" in default_text.split(" (")[0]:
        # ``pt=612|"210 mm"``: the default lists alternative value forms.
        return {}
    # Drop a trailing prose note: ``bool (… default true)`` or ``— …``.
    expr = re.split(r"\s+\(|\s+—\s|\s+-\s", expr, maxsplit=1)[0].strip()
    expr = expr.rstrip("?").strip()
    spec = _expr_spec(expr)
    return _with_default(spec, default_text) if default_text else spec


def typed_properties(signature: Any) -> dict[str, dict[str, Any]]:
    """Each documented parameter with the schema :func:`fragment_schema` derives."""
    if not isinstance(signature, str):
        return {}
    props: dict[str, dict[str, Any]] = {}
    for segment in top_level_segments(signature):
        match = _KEY.match(segment)
        if not match or match["key"] in props:
            continue
        rest = segment[match.end() :].lstrip()
        if rest and rest[0] not in ':=|(,?"' and not rest.startswith("→"):
            continue
        props[match["key"]] = fragment_schema(segment)
    return props
