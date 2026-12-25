"""CONN-CRAFT-SUITE-API-APPS-R018.1 to R018.5: the component lifecycle machine."""

from __future__ import annotations

import asyncio

import pytest

from craft_suite_api import _tier1_readiness
from craft_suite_api.lifecycle import (
    BACKEND,
    BACKOFF,
    DEGRADED,
    READY,
    STATES,
    STOPPED,
    UNCONFIGURED,
    WARMING,
    Component,
    LifecycleTransitionRefused,
    transition,
)

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R018")

# id -> (from, event, failures, to)
OUTCOMES = {
    "activate": (UNCONFIGURED, "registry_loaded", 0, WARMING),
    "settle": (WARMING, "cycle_ok", 0, READY),
    "first_failure": (WARMING, "cycle_fail", 1, DEGRADED),
    "third_failure": (DEGRADED, "cycle_fail", 3, BACKOFF),
    "retry_ok_from_degraded": (DEGRADED, "cycle_ok", 0, READY),
    "retry_ok_from_backoff": (BACKOFF, "cycle_ok", 0, READY),
    "removed": (READY, "removed", 0, STOPPED),
}


@pytest.fixture(autouse=True)
def _reset():
    BACKEND.state, BACKEND.code, BACKEND.failures = UNCONFIGURED, "", 0
    yield
    BACKEND.state, BACKEND.code, BACKEND.failures = UNCONFIGURED, "", 0


@pytest.mark.parametrize("outcome", list(OUTCOMES))
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R018.3")
def test_every_backend_outcome_maps_to_one_lifecycle_state(outcome) -> None:
    src, event, failures, dst = OUTCOMES[outcome]
    assert dst in STATES
    assert transition("x", src, event, failures=failures) == dst


@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R018.1")
def test_backend_unconfigured_stays_unconfigured(monkeypatch) -> None:
    monkeypatch.delenv("CRAFT_SUITE_API_BASE_URL", raising=False)
    asyncio.run(_tier1_readiness())
    assert BACKEND.state == UNCONFIGURED and BACKEND.code == "BACKEND_NOT_CONFIGURED"


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R011")
def test_an_illegal_probe_event_is_refused_with_the_sdk_error_and_the_state_is_kept() -> (
    None
):
    component = Component("photocraft", state=READY)
    with pytest.raises(LifecycleTransitionRefused) as refused:
        component.apply("registry_loaded")
    assert refused.value.code == "LIFECYCLE_TRANSITION_REFUSED"
    assert (refused.value.component, refused.value.state, refused.value.event) == (
        "photocraft",
        READY,
        "registry_loaded",
    )
    assert component.state == READY
    with pytest.raises(LifecycleTransitionRefused):
        transition("x", STOPPED, "cycle_ok")
    with pytest.raises(LifecycleTransitionRefused):
        transition("x", WARMING, "cycle_fail", failures=3)


@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R018.5")
def test_a_broken_backend_does_not_hold_ready_and_shows_its_state(monkeypatch) -> None:
    from craft_suite_api.lifecycle import record_backend

    monkeypatch.setenv("CRAFT_SUITE_API_BASE_URL", "http://craft.example.invalid")
    record_backend(configured=False, invalid_code="BACKEND_CONFIG_INVALID")
    answer = asyncio.run(_tier1_readiness())
    assert answer.ready is True
    assert answer.detail["backend"] == "invalid"
    assert answer.detail["state_backend"] == DEGRADED
