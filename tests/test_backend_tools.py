"""The backend API served as one typed tool per operation.

CONN-CRAFT-SUITE-API-R007 (coverage and typed schemas), R008 (write
governance: typed refusals and audit) and R009 (hot-path proof).
"""

from __future__ import annotations

import base64
import json
import logging
import time
from pathlib import Path

import httpx
import pytest
from fastmcp import Client
from mcp.shared.exceptions import MCPError
from scion_sdk.testing.approval import issue_approval

from craft_suite_api.backend import (
    NAMESPACE,
    WRITES_DISABLED,
    backend_document,
    operation_classes,
    operation_count,
    operation_id,
    tool_names,
)
from craft_suite_api.error_authority import BACKEND_NOT_CONFIGURED

from .conftest import ORIGIN

TYPED_KEYS = ("type", "$ref", "anyOf", "oneOf", "allOf", "const", "enum")
TAGS = {"success": True, "tags": [], "maybe_cursor": None}


def _untyped(schema: dict) -> list[str]:
    return [
        name
        for name, prop in schema.get("properties", {}).items()
        if not any(key in prop for key in TYPED_KEYS)
    ]


def _never(request: httpx.Request) -> httpx.Response:
    raise AssertionError(f"no request may be sent: {request.method} {request.url}")


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R007")
@pytest.mark.spec("CONN-CRAFT-SUITE-API-R011")
async def test_every_operation_is_one_typed_tool(backend):
    server = backend(_never, configured=False)
    async with Client(server) as client:
        tools = await client.list_tools()
    names = [tool.name for tool in tools]
    assert len(names) == len(set(names))
    assert len(tools) >= operation_count() >= 268
    assert set(tool_names().values()) <= set(names)
    assert all(len(f"{NAMESPACE}_{name}") <= 64 for name in names)
    for tool in tools:
        assert tool.input_schema["type"] == "object", tool.name
        assert _untyped(tool.input_schema) == [], tool.name
        assert tool.output_schema is not None, tool.name
        read_only = operation_classes()[operation_id(tool.name)] == "read"
        assert tool.annotations.readOnlyHint is read_only, tool.name
        assert "confirm" not in tool.input_schema["properties"], tool.name


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R007")
def test_served_document_is_built_from_the_pinned_source():
    import hashlib

    from craft_suite_api.backend_spec import pinned_source

    # Nothing generated is committed: the served description is repaired from
    # the shipped published document at first use, after its pin is checked.
    package = Path(__file__).resolve().parents[1] / "craft_suite_api"
    assert not (package / "backend_openapi.json").exists()
    data, provenance = pinned_source()
    assert hashlib.sha256(data).hexdigest() == provenance["sha256"]
    document = backend_document()
    assert "servers" not in document
    assert document["components"]["securitySchemes"]["signed_session"]["name"] == (
        "session"
    )


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R008")
async def test_unconfigured_backend_refuses_typed(backend):
    server = backend(_never, configured=False)
    async with Client(server) as client:
        result = await client.call_tool("list_tags_handler", {})
    assert result.structured_content == {
        "cancelled": True,
        "operation": f"{NAMESPACE}_list_tags_handler",
        "reason": BACKEND_NOT_CONFIGURED,
        "write_class": "read",
    }


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R008")
@pytest.mark.parametrize(
    ("tool", "arguments", "klass"),
    [
        ("omni_api_image_generate_handler", {"prompt": "a lighthouse"}, "generation"),
        (
            "omni_upload_image_media_file_handler",
            {"uuid_idempotency_token": "u1", "file": "aGk="},
            "upload",
        ),
        ("logout_handler", {}, "account"),
    ],
)
async def test_writes_disabled_refuse_typed_and_audit(
    backend, caplog, tool, arguments, klass
):
    server = backend(_never, allow_writes=False)
    caplog.set_level(logging.INFO, logger="craft_suite_api.audit")
    async with Client(server) as client:
        result = await client.call_tool(tool, arguments, raise_on_error=False)
    assert result.structured_content == {
        "cancelled": True,
        "operation": f"{NAMESPACE}_{tool}",
        "reason": WRITES_DISABLED,
        "write_class": klass,
    }
    record = [r for r in caplog.records if r.name == "craft_suite_api.audit"][-1]
    assert (record.getMessage(), record.tool, record.write_class) == (
        "refused",
        f"{NAMESPACE}_{tool}",
        klass,
    )


async def _approved(client: Client, tool: str, arguments: dict):
    """The call of a write that a person has approved."""
    meta = {"arbora/approval_ref": issue_approval(tool, arguments)}
    return await client.call_tool(tool, arguments, meta=meta, raise_on_error=False)


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R006")
@pytest.mark.spec("CONN-CRAFT-SUITE-API-R008")
async def test_a_write_is_sent_only_after_an_approval(connector, caplog, monkeypatch):
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={"success": True, "removed_count": 0})

    server = connector(respond, allow_writes=True)
    # The build sets the log up anew, with its own handler and level.
    monkeypatch.setattr(logging.getLogger(), "handlers", [caplog.handler])
    tool = f"{NAMESPACE}_clear_media_file_tags_handler"
    async with Client(server) as client:
        with pytest.raises(MCPError, match="approval_required"):
            await client.call_tool(tool, {"media_file_token": "m1"})
        assert sent == []
        await _approved(client, tool, {"media_file_token": "m1"})
    assert [(r.method, r.url.path) for r in sent] == [
        ("POST", "/v1/tags/media_file/clear/m1")
    ]
    audit = [r for r in caplog.records if r.name == "craft_suite_api.audit"]
    assert [r.getMessage() for r in audit] == ["sent"]


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R008")
async def test_upload_sends_the_decoded_file_as_a_binary_part(connector):
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={"success": True, "media_file_token": "f1"})

    server = connector(respond, allow_writes=True)
    payload = bytes(range(256))
    encoded = base64.b64encode(payload).decode()
    async with Client(server) as client:
        await _approved(
            client,
            f"{NAMESPACE}_omni_upload_image_media_file_handler",
            {"uuid_idempotency_token": "u1", "file": encoded},
        )
    (request,) = sent
    assert request.url.path == "/v1/omni_api/upload/image"
    assert request.headers["content-type"].startswith("multipart/form-data")
    assert payload in request.content


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R009")
async def test_hot_path_read_reaches_the_exact_route_with_the_session(backend):
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json=TAGS)

    server = backend(respond)
    async with Client(server) as client:
        # The client reads every tool schema before its first call; the row is
        # about the read call, so the listing is done first.
        await client.list_tools()
        started = time.perf_counter()
        result = await client.call_tool("list_tags_handler", {})
        elapsed = time.perf_counter() - started
    (request,) = sent
    assert str(request.url) == f"{ORIGIN}/v1/tags/list"
    assert request.headers["session"] == "synthetic-session"
    assert json.loads(json.dumps(result.structured_content)) == TAGS
    assert elapsed < 1.0


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R007")
def test_repairs_keep_json_bodies_and_open_response_enums():
    document = backend_document()
    flux = document["paths"]["/v1/generate/image/flux_1_schnell_text_to_image"]["post"]
    # A bogus `request` path parameter beside a JSON body is dropped; the
    # operation is not mistaken for a multipart upload.
    assert [p["name"] for p in flux.get("parameters", [])] == []
    assert list(flux["requestBody"]["content"]) == ["application/json"]
    # Response-only schemas carry no closed enum: the live backend answers
    # values the published description does not list.
    schemas = document["components"]["schemas"]
    models = document["paths"]["/v1/omni_gen/models/image"]["get"]
    ref = models["responses"]["200"]["content"]["application/json"]["schema"]["$ref"]
    assert "enum" not in json.dumps(schemas[ref.rsplit("/", 1)[1]])


# A live answer of the image model listing: quality options and a model the
# published description's enums do not list.
LIVE_IMAGE_MODELS = json.loads(
    '{"success": true, "models": [{"model": "gpt_image_2p5_flare", "model_creator": "open_ai", "full_name": "GPT Image 2.5 Flare", "text_prompt_supported": true, "image_refs_supported": true, "aspect_ratio_options": ["auto", "square", "square_hd", "tall_three_by_four", "tall_nine_by_sixteen", "wide_four_by_three", "wide_sixteen_by_nine"], "aspect_ratio_default": "square", "aspect_ratio_default_when_editing": "auto", "resolution_options": ["one_k", "two_k", "three_k", "four_k"], "resolution_default": "one_k", "quality_options": ["auto", "max", "xhigh", "high", "medium", "low"], "default_quality": "high", "batch_size_min": 1, "batch_size_max": 4, "batch_size_default": 1}], "providers": [{"provider": "artcraft", "models": [{"model": "flux_1_dev"}, {"model": "flux_1_schnell"}, {"model": "flux_pro_1p1"}, {"model": "flux_pro_1p1_ultra"}, {"model": "gpt_image_1p5"}, {"model": "gpt_image_2"}, {"model": "gpt_image_2p5_flare"}, {"model": "gpt_image_2p5_sunburst"}, {"model": "seedream_4"}, {"model": "seedream_4p5"}, {"model": "seedream_5_lite"}, {"model": "seedream_5p0_pro"}, {"model": "seedream_5p0_pro_u"}, {"model": "nano_banana"}, {"model": "nano_banana_2"}, {"model": "nano_banana_pro"}]}]}'
)


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R007")
async def test_a_live_answer_outside_the_published_enums_passes(backend):
    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=LIVE_IMAGE_MODELS)

    server = backend(respond)
    async with Client(server) as client:
        result = await client.call_tool("omni_gen_image_models_handler", {})
    assert not result.is_error
    assert result.structured_content["models"][0]["quality_options"][0] == "auto"
