"""What the connector corrects in the published backend description (R014).

This is the one place for a fault of the publisher. The shipped document stays byte for
byte as published, and :func:`craft_suite_api.backend_spec.normalize` applies these rules
to whatever document is pinned, so a new download does not bring a fault back.

* The address of an operation names its parameters. The document often describes them as
  one parameter ``path``, as the body, or not at all, and no call could fill the address
  then.
"""

from __future__ import annotations

import re
from typing import Any

__all__ = ["name_address_parameters"]

_PLACE = re.compile(r"\{(\w+)\}")


def name_address_parameters(operation: dict, schemas: dict, address: str) -> None:
    """Describe exactly the parameters that ``address`` names, each with its type."""
    named = _PLACE.findall(address)
    given = operation.get("parameters", [])
    described = [each for each in given if each.get("in") == "path"]
    if {each.get("name") for each in described} == set(named):
        return
    typed = _described_types(described, schemas)
    body = _body_fields(operation, schemas)
    if set(body) == set(named):
        typed |= body
        del operation["requestBody"]
    operation["parameters"] = [
        {
            "name": name,
            "in": "path",
            "required": True,
            "schema": typed.get(name) or {"type": "string"},
        }
        for name in named
    ] + [each for each in given if each.get("in") != "path"]


def _described_types(described: list[dict], schemas: dict) -> dict[str, Any]:
    """The schemas that the description gives for an address, by name."""
    typed: dict[str, Any] = {}
    for each in described:
        held = each.get("schema", {}).get("$ref", "").rsplit("/", 1)[-1]
        typed |= schemas.get(held, {}).get("properties", {})
        typed.setdefault(str(each.get("name")), each.get("schema"))
    return typed


def _body_fields(operation: dict, schemas: dict) -> dict[str, Any]:
    """The fields of the JSON body, or nothing."""
    content = operation.get("requestBody", {}).get("content", {})
    held = content.get("application/json", {}).get("schema", {}).get("$ref", "")
    return schemas.get(held.rsplit("/", 1)[-1], {}).get("properties", {})
