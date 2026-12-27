"""Values that a schema of the backend description allows."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

_FORMATS = {
    "date-time": "2026-01-01T00:00:00Z",
    "uri": "https://media.example/a.png",
}
_VALUES = {"integer": 7, "number": 7.5, "boolean": True}


def _plain(schema: dict[str, Any], types: Mapping[str, Any]) -> dict[str, Any]:
    """``schema`` behind its references, in the first form that is not null."""
    if reference := schema.get("$ref"):
        return _plain(types.get(reference.rsplit("/", 1)[1], {}), types)
    forms = (schema.get(form, ()) for form in ("allOf", "anyOf", "oneOf"))
    options = [each for form in forms for each in form if each.get("type") != "null"]
    return _plain(options[0], types) if options else schema


def _kind(schema: dict[str, Any]) -> str:
    """The one type of ``schema`` that is not null."""
    stated = schema.get("type", "object")
    kinds = [stated] if isinstance(stated, str) else stated
    return next(each for each in kinds if each != "null")


def _single(schema: dict[str, Any], mark: str) -> Any:
    """A value for a schema that holds no other one."""
    fixed = [each for each in schema.get("enum", ()) if each is not None]
    text = _FORMATS.get(schema.get("format", ""), mark)
    return fixed[0] if fixed else _VALUES.get(_kind(schema), text)


def sample(
    schema: dict[str, Any],
    types: Mapping[str, Any],
    mark: str,
    *,
    optional: bool = False,
) -> Any:
    """A value for ``schema``: a text carries ``mark``, which names its field.

    An object has its required fields, and with ``optional`` all of them.
    """
    schema = _plain(schema, types)
    if _kind(schema) == "array":
        return [sample(schema.get("items", {}), types, mark, optional=optional)]
    if "enum" in schema or _kind(schema) != "object":
        return _single(schema, mark)
    fields = schema.get("properties", {})
    wanted = fields if optional else schema.get("required", ())
    return {
        name: sample(field, types, f"{mark}.{name}", optional=optional)
        for name, field in fields.items()
        if name in wanted
    }
