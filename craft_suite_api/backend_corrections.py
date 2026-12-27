"""What the connector corrects in the published backend description (R014 to R017).

This is the one place for a fault of the publisher. The shipped document stays byte for
byte as published, and :func:`craft_suite_api.backend_spec.normalize` applies these rules
to whatever document is pinned, so a new download does not bring a fault back.

* The address of an operation names its parameters. The document often describes them as
  one parameter ``path``, as the body, or not at all, and no call could fill the address
  then.
* An answer leaves out each field of :data:`WITHHELD`. The description gives it the name
  of a secret and no type, and no other tool needs it from there.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from typing import Any

__all__ = [
    "WITHHELD",
    "describe_for_a_caller",
    "name_address_parameters",
    "shut_forms",
    "withhold_from_answer",
    "withhold_from_description",
]

#: operationId -> the fields that its answer leaves out, each as a path.
WITHHELD: dict[str, tuple[str, ...]] = {
    "get_profile_handler": ("maybe_moderator_fields.maybe_mod_user_token",),
    "moderation_get_job_by_token_handler": (
        "job.maybe_creator_anonymous_visitor_token",
        "job.uuid_idempotency_token",
    ),
    "moderator_list_all_available_user_feature_flags_handler": ("user_token",),
    "moderator_list_user_feature_flags_handler": ("user_token",),
}

#: Operations whose description tells how the backend is written, not what a caller gets.
#: Their summary says it.
_ABOUT_THE_CODE = frozenset(
    {"omni_api_video_generate_handler", "omni_gen_video_generate_handler"}
)

#: Types with forms that the backend never mixes, and that the document leaves open: an
#: answer of the longer form then fits the shorter one too.
_SHUT_FORMS = ("MediaFileModelDetails",)

_PLACE = re.compile(r"\{(\w+)\}")


def shut_forms(schemas: dict) -> None:
    """Say of each form of these types that it holds only the fields that it names."""
    for name in _SHUT_FORMS:
        for form in schemas.get(name, {}).get("oneOf", ()):
            form.setdefault("additionalProperties", False)


def describe_for_a_caller(operation: dict) -> None:
    """Take out a description that is a note to the programmer of the backend."""
    if operation.get("operationId") in _ABOUT_THE_CODE:
        operation.pop("description", None)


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


def _records(schema: Any, schemas: dict) -> Iterator[dict]:
    """Each object schema that ``schema`` allows."""
    if not isinstance(schema, dict):
        return
    if reference := schema.get("$ref"):
        yield from _records(schemas.get(reference.rsplit("/", 1)[1]), schemas)
    for form in ("allOf", "anyOf", "oneOf"):
        for option in schema.get(form, ()):
            yield from _records(option, schemas)
    if "properties" in schema:
        yield schema


def _behind(answers: list[Any], steps: list[str], schemas: dict) -> list[dict]:
    """Each object schema that ``steps`` lead to from ``answers``."""
    found = [record for each in answers for record in _records(each, schemas)]
    for step in steps:
        fields = [record["properties"].get(step) for record in found]
        found = [record for each in fields for record in _records(each, schemas)]
    return found


def withhold_from_description(operation: dict, schemas: dict) -> None:
    """Take the withheld fields out of the answer that ``operation`` describes."""
    answers = [
        content.get("schema")
        for response in operation.get("responses", {}).values()
        for content in response.get("content", {}).values()
    ]
    for path in WITHHELD.get(operation.get("operationId", ""), ()):
        *above, last = path.split(".")
        for record in _behind(answers, above, schemas):
            record["properties"].pop(last, None)
            if last in record.get("required", ()):
                record["required"].remove(last)


def withhold_from_answer(operation: str, answer: Any) -> Any:
    """``answer`` of ``operation`` without its withheld fields."""
    for path in WITHHELD.get(operation, ()):
        answer = _without(answer, path.split("."))
    return answer


def _without(value: Any, steps: list[str]) -> Any:
    if not isinstance(value, dict) or steps[0] not in value:
        return value
    kept = {key: item for key, item in value.items() if key != steps[0]}
    if len(steps) > 1:
        kept[steps[0]] = _without(value[steps[0]], steps[1:])
    return kept
