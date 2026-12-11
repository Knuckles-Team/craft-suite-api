"""Parsing one app's registry listing into command entries (R017).

figcraft lists text lines: ``id[*] — label {params}`` (``*`` = undoable).
Every other app answers JSON, in any wrapper. ``parse_registry`` accepts both
forms, keeps the first entry of every id and drops the entries an app marks
``planned``.
"""

from __future__ import annotations

import json
import re
from typing import Any

__all__ = ["parse_registry"]

# figcraft lists text lines: ``id[*] — label {params}`` (``*`` = undoable).
_TEXT_LINE = re.compile(r"^(?P<id>[A-Za-z0-9_.:/\-]+)(?P<undo>\*)? — (?P<rest>.*)$")


def _unwrap(obj: Any) -> list[Any]:
    if isinstance(obj, dict):
        for key in ("commands", "items", "result"):
            if isinstance(obj.get(key), list):
                return list(obj[key])
        return []
    return list(obj) if isinstance(obj, list) else []


def _text_entries(stripped: str) -> list[Any]:
    entries: list[Any] = []
    for line in stripped.splitlines():
        match = _TEXT_LINE.match(line.strip())
        if match:
            entries.append(
                {
                    "id": match["id"],
                    "undoable": bool(match["undo"]),
                    "label": match["rest"].split(" {", 1)[0],
                    "params": "{" + match["rest"].split(" {", 1)[1]
                    if " {" in match["rest"]
                    else None,
                }
            )
    return entries


def _json_entries(stripped: str) -> list[Any]:
    try:
        obj, _ = json.JSONDecoder().raw_decode(stripped)
    except ValueError:
        obj = None
    return _unwrap(obj)


def parse_registry(text: str, structured: Any = None) -> list[dict[str, Any]]:
    """The command entries of one app's listing: JSON (any wrapper) or text lines.

    Every entry has an ``id``; duplicate ids keep the first entry. A
    listing in no known form returns no entry.
    """
    entries: list[Any] = _unwrap(structured) if structured is not None else []
    stripped = text.strip()
    if not entries and stripped[:1] in "[{":
        entries = _json_entries(stripped)
    if not entries:
        entries = _text_entries(stripped)
    seen: set[str] = set()
    out: list[dict[str, Any]] = []
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            continue
        if entry["id"] in seen or entry.get("planned") is True:
            continue
        seen.add(entry["id"])
        out.append(entry)
    return out
