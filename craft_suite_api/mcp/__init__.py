"""The connector's tool registrars.

The backend API is one tool per operation (CONN-CRAFT-SUITE-API-R007); a
backend setting that cannot be used never stops the server: every backend
tool answers the typed refusal ``BACKEND_CONFIG_INVALID`` instead
(CONN-CRAFT-SUITE-API-APPS-R001). Every suite app's engine command is one tool
(CONN-CRAFT-SUITE-API-APPS-R017). Each app's command tools warm independently
(CONN-CRAFT-SUITE-API-APPS-R018).
"""

import logging

from scion_sdk.config import ConfigurationError, csv_values, setting

from ..app_class_transform import ClassedAppTools
from ..app_command_provider import AppCommandProvider
from ..app_dispatch import dispatch_tool_names
from ..app_session_tracker import SessionTracker
from ..app_tool_transforms import (
    ExchangeOutputPaths,
    HideDispatchTools,
)
from ..auth import PLACEHOLDER_ORIGIN, backend_settings, build_client
from ..backend import NAMESPACE, Gate, build_backend_server
from ..dry_run import DryRunGuard
from ..error_authority import BACKEND_CONFIG_INVALID
from ..lifecycle import record_backend
from ..upstreams import UPSTREAMS

__all__ = [
    "register_app_command_tools",
    "register_backend_tools",
    "register_suite_tools",
]

_logger = logging.getLogger(__name__)


def _backend_gate():
    """The client and gate; unusable settings give a refusing gate, never a raise."""
    import httpx

    try:
        settings = backend_settings()
        client = build_client(settings)
    except (ConfigurationError, ValueError, OSError, RuntimeError, LookupError) as exc:
        # The cause names the bad setting's rule, never a credential value.
        _logger.warning("%s: backend tools refuse: %s", BACKEND_CONFIG_INVALID, exc)
        record_backend(configured=False, invalid_code=BACKEND_CONFIG_INVALID)
        gate = Gate(
            configured=False, allow_writes=False, refusal=BACKEND_CONFIG_INVALID
        )
        return httpx.AsyncClient(base_url=PLACEHOLDER_ORIGIN), gate
    record_backend(configured=settings.configured)
    return client, Gate(
        configured=settings.configured, allow_writes=settings.allow_writes
    )


def register_backend_tools(mcp):
    """Mount every backend operation as ``craft_suite_<operationId>``."""
    client, gate = _backend_gate()
    mcp.mount(build_backend_server(client, gate), namespace=NAMESPACE)


def register_suite_tools(mcp):
    """Serve the declared suite apps as the suite data resource."""

    @mcp.resource("craft-suite://apps", mime_type="application/json")
    def suite_apps() -> str:
        """The apps of the suite, each with its served namespace and state."""
        import json

        return json.dumps(
            [{"app": decl.name, "enabled": decl.enabled} for decl in UPSTREAMS]
        )


def register_app_command_tools(mcp):
    """Serve each declared app's engine commands as ``<app>_cmd_<id>`` tools."""
    disabled = set(csv_values(setting("SCION_UPSTREAMS_DISABLED", "")))
    apps = {
        decl.name: (decl.command, *decl.args)
        for decl in UPSTREAMS
        if decl.enabled and decl.name not in disabled and decl.command
    }
    if not apps:
        return
    # Each app warms on its own; sessions hear tools/list_changed as each one
    # lands (CONN-CRAFT-SUITE-API-APPS-R018).
    tracker = SessionTracker(mcp)
    mcp.add_middleware(tracker)
    commands = AppCommandProvider(
        apps,
        tracker=tracker,
        wait_s=setting("CRAFT_SUITE_WARMUP_WAIT_S", 20.0),
        retry_s=setting("CRAFT_SUITE_REGISTRY_RETRY_S", 15.0),
    )
    # Before the SDK's approval check, which lets a dry run pass
    # (CONN-CRAFT-SUITE-API-APPS-R025).
    mcp.add_middleware(DryRunGuard(commands))
    mcp.add_provider(commands)
    mcp.add_transform(HideDispatchTools(dispatch_tool_names(tuple(apps))))
    mcp.add_transform(ExchangeOutputPaths())
    mcp.add_transform(ClassedAppTools(tuple(apps)))
