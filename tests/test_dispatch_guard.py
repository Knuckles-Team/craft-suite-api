"""A call to an app's command router has the effect of the command inside it (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R084)."""

from __future__ import annotations

import asyncio

import pytest
from scion_sdk.mcp.dispatch_effect import DispatchEffect, dispatch_effect, guard_dispatch

from craft_suite_api.dispatch_guard import classify_command, router_calls

pytestmark = [pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R084")]


def _effect(name: str, arguments: dict) -> DispatchEffect:
    calls = router_calls(name, arguments)
    assert calls is not None
    return dispatch_effect(calls, lambda call: classify_command(*call))


def test_a_known_edit_through_the_router_stays_free() -> None:
    assert _effect("cadcraft_execute", {"command": "layer.new"}) is DispatchEffect.WRITE


def test_an_export_through_the_router_waits() -> None:
    assert _effect("filmcraft_command_run", {"id": "file.exportMedia"}) is DispatchEffect.DESTRUCTIVE


def test_a_command_no_table_names_waits() -> None:
    assert _effect("cadcraft_execute", {"command": "run_script"}) is DispatchEffect.DESTRUCTIVE
    assert _effect("cadcraft_execute", {}) is DispatchEffect.DESTRUCTIVE


def test_a_send_hidden_in_a_batch_waits(monkeypatch) -> None:
    monkeypatch.delenv("SCION_ALLOW_DESTRUCTIVE", raising=False)
    arguments = {"steps": [{"id": "layer.new"}, {"id": "mail.send"}, {"id": "pline"}]}
    calls = router_calls("designcraft_batch", arguments)
    refused = asyncio.run(
        guard_dispatch(None, "designcraft_batch", calls, lambda call: classify_command(*call), arguments)
    )
    assert refused is not None and refused["cancelled"] is True


def test_a_name_that_is_no_router_is_not_resolved() -> None:
    assert router_calls("cadcraft_cmd_zoom_extents", {}) is None
