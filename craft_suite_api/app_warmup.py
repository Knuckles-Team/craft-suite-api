"""Each app's warm-up state, as the readiness probe and the calls read it.

``WARMUP`` is the live warm-up state of the running server, defined and owned
by this module: the provider's ``start`` writes it, the readiness probe and
the package init read it. Every app is one component of the lifecycle machine
in :mod:`craft_suite_api.lifecycle`: ``warming`` until the first load attempt
settles, then ``Ready`` (its tools are served), ``Degraded`` (unreadable,
retried in the background) or ``Backoff`` (the retries are used up). The
only writers of an app's state are :meth:`AppWarmup.settle_ok` and
:meth:`AppWarmup.settle_failed`, and both go through ``lifecycle.transition``
(CONN-CRAFT-SUITE-API-APPS-R018.1, R018.3). Every state change is an
:class:`asyncio.Event` per app, so a call can wait on one app without
waiting on the others (CONN-CRAFT-SUITE-API-APPS-R018).
"""

from __future__ import annotations

import asyncio
import contextlib
import time
from collections.abc import Sequence
from typing import Any

from .lifecycle import (
    BACKOFF,
    BACKOFF_AFTER,
    CYCLE_FAIL,
    CYCLE_OK,
    DEGRADED,
    READY,
    REGISTRY_LOADED,
    WARMING,
    Component,
)

__all__ = [
    "APP_REGISTRY_UNREADABLE",
    "APP_WARMING",
    "WARMUP",
    "AppWarmup",
]

#: A registry that could not be listed or parsed; the app serves no command tools.
APP_REGISTRY_UNREADABLE = "APP_REGISTRY_UNREADABLE"
#: A call to a command of an app whose registry is still loading (retryable).
APP_WARMING = "APP_WARMING"


class AppWarmup:
    """Each app's lifecycle record, as the readiness probe and the calls read it."""

    def __init__(self, apps: Sequence[str]) -> None:
        self.components: dict[str, Component] = {a: Component(a) for a in apps}
        for component in self.components.values():
            component.apply(REGISTRY_LOADED)  # activate: Unconfigured -> warming
        self.counts: dict[str, int] = {}
        self.started = time.monotonic()
        self.settled_at: dict[str, float] = {}
        self._events: dict[str, asyncio.Event] = {}

    @property
    def states(self) -> dict[str, str]:
        return {app: c.state for app, c in self.components.items()}

    def _event(self, app: str) -> asyncio.Event:
        if app not in self._events:
            self._events[app] = asyncio.Event()
            if self.components[app].state != WARMING:
                self._events[app].set()
        return self._events[app]

    def _settled(self, app: str, count: int) -> None:
        self.counts[app] = count
        self.settled_at.setdefault(app, round(time.monotonic() - self.started, 3))
        self._event(app).set()

    def settle_ok(self, app: str, count: int) -> None:
        self.components[app].apply(CYCLE_OK)
        self._settled(app, count)

    def settle_failed(self, app: str, *, exhausted: bool) -> None:
        """One failed load: warming to Degraded, and Backoff once retries are used."""
        component = self.components[app]
        failures = component.failures + 1
        if component.state == WARMING:
            component.apply(CYCLE_FAIL, code=APP_REGISTRY_UNREADABLE, failures=1)
        component.failures = failures
        if exhausted and component.state == DEGRADED:
            component.apply(
                CYCLE_FAIL, code=APP_REGISTRY_UNREADABLE, failures=BACKOFF_AFTER
            )
            component.failures = failures
        self._settled(app, 0)

    async def wait(self, app: str, timeout_s: float) -> str:
        """The app's state after waiting at most ``timeout_s`` for it to settle."""
        component = self.components.get(app)
        if component is None:
            return DEGRADED
        if component.state == WARMING and timeout_s > 0:
            with contextlib.suppress(TimeoutError):
                await asyncio.wait_for(self._event(app).wait(), timeout_s)
        return component.state

    @property
    def settled(self) -> bool:
        return all(c.state != WARMING for c in self.components.values())

    def readiness_detail(self) -> dict[str, Any]:
        """Scalar fields for ``/ready``: every app's state, counts derived from them.

        The server is ready once no app is ``warming``; a Degraded or Backoff
        app is visible here and never holds the pod out of service
        (CONN-CRAFT-SUITE-API-APPS-R018.5).
        """

        def named(*states: str) -> str:
            return ",".join(
                sorted(a for a, c in self.components.items() if c.state in states)
            )

        detail: dict[str, Any] = {
            "apps_ready": sum(1 for c in self.components.values() if c.state == READY),
            "apps_warming": named(WARMING),
            "apps_failed": named(DEGRADED, BACKOFF),
            "app_command_tools": sum(self.counts.values()),
            # Seconds from server start until the last app settled (None: warming).
            "apps_settled_s": max(self.settled_at.values(), default=0.0)
            if self.settled
            else None,
        }
        for app, c in sorted(self.components.items()):
            detail[f"state_{app}"] = c.state
        return detail


#: The live warm-up state of the running server (``None`` before it serves).
WARMUP: AppWarmup | None = None
