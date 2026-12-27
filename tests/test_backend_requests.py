"""Every described operation can build its request (CONN-CRAFT-SUITE-API-R014)."""

from __future__ import annotations

import json
import re
from typing import Any
from urllib.parse import unquote

import httpx
import pytest

from craft_suite_api.backend import backend_document, tool_names
from craft_suite_api.backend_spec import METHODS, pinned_source
from tests.described_values import sample

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-R014")

_ADDRESSES = {
    operation["operationId"]: (method.upper(), address)
    for address, item in backend_document()["paths"].items()
    for method, operation in item.items()
    if method in METHODS
}


def _sent(request: httpx.Request, address: str) -> dict[str, Any]:
    """The arguments that ``request`` carries, read back from its three places."""
    pattern = re.sub(r"\\\{(\w+)\\\}", r"(?P<\1>[^/]+)", re.escape(address))
    path = re.fullmatch(pattern, unquote(request.url.raw_path.decode().split("?")[0]))
    assert path is not None, f"{request.url} is no address of {address}"
    found: dict[str, Any] = {**path.groupdict(), **dict(request.url.params)}
    if request.headers.get("content-type", "").startswith("application/json"):
        body = json.loads(request.content)
        found |= body if isinstance(body, dict) else {"body": body}
    elif request.content:
        names = re.findall(rb'name="([^"]+)"', request.content)
        found |= {name.decode(): True for name in names}
    return found


@pytest.mark.parametrize("operation", sorted(_ADDRESSES))
async def test_an_operation_sends_every_argument(backend, operation: str) -> None:
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(204)

    server = backend(respond, allow_writes=True)
    tool = await server.get_tool(tool_names()[operation])
    schema = tool.parameters
    arguments = {
        name: sample(field, schema.get("$defs", {}), f"a-{name}")
        for name, field in schema["properties"].items()
        if name != "confirm"
    }
    await tool.run(arguments)
    method, address = _ADDRESSES[operation]
    (request,) = sent
    assert request.method == method
    received = _sent(request, address)
    assert set(received) == set(arguments)
    for name in re.findall(r"\{(\w+)\}", address):
        assert received[name] == str(arguments[name])


def test_the_published_document_has_the_fault_that_is_corrected() -> None:
    published = json.loads(pinned_source()[0])
    wrong = 0
    for address, item in published["paths"].items():
        for method in METHODS:
            given = item.get(method, {}).get("parameters", [])
            named = {each["name"] for each in given if each["in"] == "path"}
            if method in item:
                wrong += named != set(re.findall(r"\{(\w+)\}", address))
    assert wrong > 0, "the publisher corrected it: name_address_parameters can go"
