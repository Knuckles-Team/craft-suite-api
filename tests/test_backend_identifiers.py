"""The key of a record reaches the next tool, and a credential does not (R015, R016)."""

from __future__ import annotations

import json
from typing import Any

import httpx
import pytest
from fastmcp import Client
from scion_sdk.mcp.secret_redaction import plain_table_of

from craft_suite_api.backend import NAMESPACE, tool_names
from craft_suite_api.backend_corrections import WITHHELD, withhold_from_answer
from craft_suite_api.backend_spec import pinned_source
from craft_suite_api.surface.backend.identifiers import PLAIN_FIELDS, PLAIN_TYPES
from tests.described_values import sample

MASKED = "[REDACTED_SECRET]"
PUBLISHED = json.loads(pinned_source()[0])
# The text of a key says its type.
TYPES = {
    name: {"enum": [f"a-{name}"]}
    if name.endswith("Token") and schema.get("type") == "string"
    else schema
    for name, schema in PUBLISHED["components"]["schemas"].items()
}


def _answers(request: httpx.Request) -> httpx.Response:
    """The described answer of the one operation whose address fits."""
    from craft_suite_api.backend import backend_document

    parts = request.url.path.split("/")

    def fits(address: str) -> bool:
        steps = address.split("/")
        return len(steps) == len(parts) and all(
            step.startswith("{") or step == part
            for step, part in zip(steps, parts, strict=True)
        )

    paths = backend_document()["paths"]
    address = min(filter(fits, paths), key=lambda each: each.count("{"))
    published = PUBLISHED["paths"][address]["get"]["responses"]
    good = next(each for status, each in published.items() if status.startswith("2"))
    schema = good["content"]["application/json"]["schema"]
    return httpx.Response(
        200,
        json={**sample(schema, TYPES, "a", optional=True), "extra_token": "unknown"},
    )


def _at(value: Any, path: str) -> Any:
    for step in path.split("."):
        value = value[0] if step == "0" else value[step]
    return value


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R016")
@pytest.mark.parametrize(
    ("first", "arguments", "path", "second", "argument"),
    [
        (
            "get_profile_handler",
            {"username": "someone"},
            "user_token",
            "list_user_wallets_handler",
            "user_token",
        ),
        (
            "list_user_wallets_handler",
            {"user_token": "u"},
            "wallets.0.token",
            "moderator_get_wallet_handler",
            "wallet_token",
        ),
        (
            "list_folders_handler",
            {},
            "folders.0.token",
            "list_folder_media_files_handler",
            "folder_token",
        ),
        (
            "list_folder_media_files_handler",
            {"folder_token": "f"},
            "media_files.0.token",
            "get_media_file_handler",
            "token",
        ),
        (
            "get_inference_job_status_handler",
            {"token": "j"},
            "state.maybe_result.entity_token",
            "get_media_file_handler",
            "token",
        ),
    ],
)
async def test_an_answer_gives_the_argument_of_the_next_tool(
    connector, first, arguments, path, second, argument
) -> None:
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return _answers(request)

    async with Client(connector(respond)) as client:
        found = await client.call_tool(f"{NAMESPACE}_{first}", arguments)
        value = _at(found.structured_content, path)
        assert value != MASKED
        assert found.structured_content["extra_token"] == MASKED
        await client.call_tool(f"{NAMESPACE}_{second}", {argument: value})
    assert value in sent[-1].url.path.split("/")


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R016")
def test_every_statement_holds_and_no_credential_is_stated(connector) -> None:
    table = plain_table_of(connector(_answers))
    assert table.faults == ()
    assert not {"ApiKeyToken", "AppSessionToken", "McpSessionToken"} & set(PLAIN_TYPES)
    for tool, paths in PLAIN_FIELDS.items():
        assert all(table.of(tool).at(path).is_by_hand for path in paths)


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R015")
@pytest.mark.parametrize("operation", sorted(WITHHELD))
async def test_a_withheld_field_is_in_no_answer(connector, operation: str) -> None:
    published: list[Any] = []

    def respond(request: httpx.Request) -> httpx.Response:
        answer = _answers(request)
        published.append(answer.json())
        return answer

    server = connector(respond)
    name = f"{NAMESPACE}_{tool_names()[operation]}"
    async with Client(server) as client:
        (tool,) = [each for each in await client.list_tools() if each.name == name]
        needed = {key: "a" for key in tool.input_schema.get("required", ())}
        result = await client.call_tool(name, needed)
    for path in WITHHELD[operation]:
        assert _at(published[0], path), "the publisher left it out; take the entry away"
        *above, last = path.split(".")
        for answer in (result.structured_content, json.loads(result.content[0].text)):
            assert last not in (_at(answer, ".".join(above)) if above else answer)
        assert last not in json.dumps(tool.output_schema)


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R015")
def test_an_answer_without_the_field_stays_as_it_is() -> None:
    answer = {"maybe_moderator_fields": None, "username": "someone"}
    assert withhold_from_answer("get_profile_handler", answer) == answer
    assert withhold_from_answer("list_tags_handler", answer) is answer


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R016")
def test_a_type_with_two_forms_shows_its_key(connector) -> None:
    places = plain_table_of(connector(_answers)).of(
        f"{NAMESPACE}_list_media_files_handler"
    )
    assert places.at("results[].origin.maybe_model.token").is_plain
