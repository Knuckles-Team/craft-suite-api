"""The governance of every backend call (CONN-CRAFT-SUITE-API-R006, R008).

Every call is refused with a typed result while the backend is not
configured; every write needs the operator's write switch and a
confirmation (elicited, or ``confirm=true``), and every write decision is
written to the audit log. The tool tagging and the widened output schema
live here too: one module owns what governance does to a backend tool
(CONN-CRAFT-SUITE-API-R011).
"""

from __future__ import annotations

import base64
import binascii
import copy
import logging
from dataclasses import dataclass
from typing import Any

import mcp.types as mt
from fastmcp.exceptions import ToolError
from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.server.providers.openapi.routing import HTTPRoute
from fastmcp.tools import InputRequiredToolResult, Tool, ToolResult
from mcp.types import InputRequiredResult, ToolAnnotations
from scion_sdk.mcp.confirmation import confirmation_refusal, ctx_confirm_destructive

from .backend_catalog import (
    CLASS_KEY,
    NAMESPACE,
    file_parts,
    operation_classes,
    operation_id,
    tool_names,
)
from .backend_schema_refs import strip_enums
from .backend_write_class import LOOKUP_TOKENS, write_is_destructive
from .error_authority import BACKEND_NOT_CONFIGURED

__all__ = [
    "CONFIRM_PARAMETER",
    "WRITES_DISABLED",
    "BackendGovernance",
    "Gate",
]

CONFIRM_PARAMETER = "confirm"
WRITES_DISABLED = "WRITES_DISABLED"
INVALID_UPLOAD = "INVALID_UPLOAD"

CONFIRM_SCHEMA = {
    "type": "boolean",
    "default": False,
    "description": (
        "Explicitly confirm this write. Needed only when the client cannot "
        "answer a confirmation prompt."
    ),
}

REFUSAL_SCHEMA = {
    "type": "object",
    "properties": {
        "cancelled": {"const": True},
        "operation": {"type": "string"},
        "reason": {"type": "string"},
        "write_class": {"type": "string"},
    },
    "required": ["cancelled", "operation"],
}

_audit = logging.getLogger("craft_suite_api.audit")


def _write_class(route: HTTPRoute) -> str:
    return str(route.extensions.get(CLASS_KEY, "write"))


def _effect(route: HTTPRoute, klass: str, name: str) -> str:
    """The effect a backend tool states: read, write or destructive."""
    if klass == "read":
        return "read"
    if write_is_destructive(route.method, klass, name):
        return "destructive"
    if set(name.lower().replace("-", "_").split("_")) & LOOKUP_TOKENS:
        return "read"
    return "write"


def _component(route: HTTPRoute, component: Any) -> None:
    """Tag, annotate and widen each tool for governance."""
    if not isinstance(component, Tool):
        return
    klass = _write_class(route)
    read_only = klass == "read"
    component.tags = set(component.tags) | {"backend", klass}
    component.annotations = ToolAnnotations(
        readOnlyHint=read_only,
        destructiveHint=write_is_destructive(route.method, klass, component.name),
        idempotentHint=route.method.upper() in ("GET", "PUT", "DELETE"),
        openWorldHint=True,
    )
    component.meta = {**(component.meta or {}), "effect": _effect(route, klass, component.name)}
    if not read_only:
        parameters = copy.deepcopy(component.parameters)
        parameters.setdefault("properties", {})[CONFIRM_PARAMETER] = CONFIRM_SCHEMA
        component.parameters = parameters
    if component.output_schema is not None:
        # The live backend answers enum values its description lacks (a model's
        # quality option "auto"); a closed enum would fail a good answer's
        # output validation. Inputs keep their enums (R007).
        schema = copy.deepcopy(component.output_schema)
        strip_enums(schema)
        output = {k: v for k, v in schema.items() if k != "$defs"}
        widened: dict[str, Any] = {"type": "object", "anyOf": [output, REFUSAL_SCHEMA]}
        if "$defs" in schema:
            widened["$defs"] = schema["$defs"]
        component.output_schema = widened


def _refusal(operation: str, reason: str, klass: str) -> ToolResult:
    payload = {
        "cancelled": True,
        "operation": operation,
        "reason": reason,
        "write_class": klass,
    }
    return ToolResult(structured_content=payload)


def _decode_files(operation: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Turn base64 file parts of an upload into binary multipart parts."""
    decoded = dict(arguments)
    for name in file_parts().get(operation, ()):
        if not isinstance(decoded.get(name), str):
            continue
        try:
            content = base64.b64decode(decoded[name], validate=True)
        except binascii.Error as exc:
            raise ToolError(f"{INVALID_UPLOAD}: {name} is not base64") from exc
        decoded[name] = (name, content, "application/octet-stream")
    return decoded


@dataclass(frozen=True)
class Gate:
    """The operator's switches the governance applies."""

    configured: bool
    allow_writes: bool
    #: The refusal code every call answers with; set when the settings are
    #: present but unusable (``BACKEND_CONFIG_INVALID``).
    refusal: str | None = None


class BackendGovernance(Middleware):
    """Typed refusals and audit for every backend call."""

    def __init__(self, gate: Gate) -> None:
        self.configured = gate.configured
        self.allow_writes = gate.allow_writes
        self.refusal = gate.refusal

    async def on_call_tool(
        self,
        context: MiddlewareContext[mt.CallToolRequestParams],
        call_next,
    ):
        operation = operation_id(context.message.name)
        name = f"{NAMESPACE}_{tool_names().get(operation, operation)}"
        klass = operation_classes().get(operation)
        if klass is None:
            return await call_next(context)
        arguments = dict(context.message.arguments or {})
        confirm = arguments.pop(CONFIRM_PARAMETER, False) is True
        if self.refusal is not None:
            return _refusal(name, self.refusal, klass)
        if not self.configured:
            return _refusal(name, BACKEND_NOT_CONFIGURED, klass)
        if klass == "read":
            return await call_next(context)
        return await self._write(
            context, call_next, operation, klass, arguments, confirm
        )

    async def _write(self, context, call_next, operation, klass, arguments, confirm):
        name = f"{NAMESPACE}_{tool_names()[operation]}"
        ctx = context.fastmcp_context
        if not self.allow_writes:
            _audit.info(
                "refused",
                extra={"tool": name, "write_class": klass, "reason": WRITES_DISABLED},
            )
            return _refusal(name, WRITES_DISABLED, klass)
        decision = await ctx_confirm_destructive(
            ctx, name, confirmation_arguments=arguments, explicit_confirm=confirm
        )
        if isinstance(decision, InputRequiredResult):
            return InputRequiredToolResult(decision)
        if decision is not True:
            _audit.info("unconfirmed", extra={"tool": name, "write_class": klass})
            payload = confirmation_refusal(ctx, name)
            payload["write_class"] = klass
            return ToolResult(structured_content=payload)
        context.message.arguments = _decode_files(operation, arguments)
        _audit.info("sent", extra={"tool": name, "write_class": klass})
        return await call_next(context)
