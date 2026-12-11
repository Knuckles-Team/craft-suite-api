"""The schema-graph helpers of the served backend description (R007).

The repairs in :mod:`craft_suite_api.backend_spec` read the document's
schema graph through these helpers: the ``$ref`` collector, the schema
closure and the enum stripper. Each is pure recursion over plain JSON
values; none holds state.
"""

from __future__ import annotations

__all__ = ["references", "schema_closure", "strip_enums"]


def references(value, found: set[str]) -> None:
    if isinstance(value, dict):
        ref = value.get("$ref")
        if isinstance(ref, str):
            found.add(ref.rsplit("/", 1)[1])
        for item in value.values():
            references(item, found)
    elif isinstance(value, list):
        for item in value:
            references(item, found)


def schema_closure(roots: set[str], schemas: dict) -> set[str]:
    seen: set[str] = set()
    todo = list(roots)
    while todo:
        name = todo.pop()
        if name in seen or name not in schemas:
            continue
        seen.add(name)
        found: set[str] = set()
        references(schemas[name], found)
        todo.extend(found - seen)
    return seen


def strip_enums(value) -> None:
    """Remove every ``enum`` constraint in a schema, in place."""
    if isinstance(value, dict):
        value.pop("enum", None)
        for item in value.values():
            strip_enums(item)
    elif isinstance(value, list):
        for item in value:
            strip_enums(item)
