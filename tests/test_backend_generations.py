"""A generation runs without a question, and to buy credits always asks (R017)."""

from __future__ import annotations

import logging

import httpx
import pytest
from fastmcp import Client
from mcp.shared.exceptions import MCPError
from scion_sdk.tool_labels import needs_approval

from craft_suite_api.backend import NAMESPACE, backend_document, tool_names
from craft_suite_api.connector_contracts import CONSEQUENCES, SENSITIVE
from craft_suite_api.surface.backend.generations import GENERATIONS
from tests.described_values import sample

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-R017")

IMAGE = f"{NAMESPACE}_omni_gen_image_generate_handler"
BALANCE = f"{NAMESPACE}_moderator_add_banked_balance_to_wallet_handler"
CHECKOUT = f"{NAMESPACE}_stripe_create_checkout_session_json_handler"


def _ok(_: httpx.Request) -> httpx.Response:
    return httpx.Response(204)


async def _tools(server) -> dict:
    return {each.name: each for each in await server.list_tools(run_middleware=False)}


async def test_only_the_named_generations_are_writes_that_run(connector) -> None:
    tools = await _tools(connector(_ok))
    writes = {
        f"{NAMESPACE}_{tool_names()[operation['operationId']]}"
        for item in backend_document()["paths"].values()
        for method, operation in item.items()
        if method != "get" and "operationId" in operation
    }
    run = {name for name in writes if not needs_approval(tools[name])}
    assert run == set(GENERATIONS)


async def test_a_generation_is_sent_without_an_approval(
    connector, caplog, monkeypatch
) -> None:
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={"success": True, "inference_job_token": "j1"})

    server = connector(respond, allow_writes=True)
    monkeypatch.setattr(logging.getLogger(), "handlers", [caplog.handler])
    async with Client(server) as client:
        await client.call_tool(IMAGE, {"prompt": "a tree"}, raise_on_error=False)
    assert [request.url.path for request in sent] == ["/v1/omni_gen/generate/image"]
    audit = [r for r in caplog.records if r.name == "craft_suite_api.audit"]
    assert [r.getMessage() for r in audit] == ["sent"]


async def test_a_generation_still_needs_the_switch(connector) -> None:
    sent: list[httpx.Request] = []
    server = connector(lambda request: sent.append(request) or _ok(request))
    async with Client(server) as client:
        refused = await client.call_tool(IMAGE, {"prompt": "a tree"})
    assert refused.structured_content["reason"] == "WRITES_DISABLED"
    assert sent == []


@pytest.mark.parametrize("name", [BALANCE, CHECKOUT])
async def test_what_buys_credits_always_asks(connector, name: str) -> None:
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(204)

    server = connector(respond, allow_writes=True)
    schema = (await _tools(server))[name].parameters
    arguments = {
        key: sample(field, schema.get("$defs", {}), key)
        for key, field in schema["properties"].items()
    }
    async with Client(server) as client:
        with pytest.raises(MCPError, match="approval_required"):
            await client.call_tool(name, arguments)
    assert sent == []


async def test_money_and_logs_are_marked(connector) -> None:
    tools = await _tools(connector(_ok))
    money = {name for name, found in CONSEQUENCES.items() if "money" in found}
    assert {BALANCE, CHECKOUT} < money and len(money) == 3
    for name in money:
        assert needs_approval(tools[name])
        assert tools[name].meta["scion/consequences"] == ["money"]
    assert len(SENSITIVE) == 4
    for name in SENSITIVE:
        assert tools[name].meta["scion/sensitive"] == ["logs"]
