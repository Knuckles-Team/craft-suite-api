"""The governance of every backend call (CONN-CRAFT-SUITE-API-R006, R008).

Every call is refused with a typed result while the backend is not
configured; every write needs the operator's write switch and the approval of
a person, which no argument of the call can give, and every write decision is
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
from scion_sdk.mcp.destructive import guard_destructive

from .backend_catalog import (
    CLASS_KEY,
    NAMESPACE,
    file_parts,
    operation_classes,
    operation_id,
    tool_names,
)
from .backend_corrections import WITHHELD, withhold_from_answer
from .backend_schema_refs import strip_enums
from .error_authority import BACKEND_NOT_CONFIGURED
from .surface.backend.generations import GENERATION_WRITES

__all__ = [
    "WRITES_DISABLED",
    "BackendGovernance",
    "Gate",
]

WRITES_DISABLED = "WRITES_DISABLED"
INVALID_UPLOAD = "INVALID_UPLOAD"

REFUSAL_SCHEMA = {
    "type": "object",
    # A closed form: it can hold no field of the answer that stands beside it.
    "additionalProperties": False,
    "properties": {
        "cancelled": {"const": True},
        "operation": {"type": "string"},
        "reason": {"type": "string"},
        "write_class": {"type": "string"},
    },
    "required": ["cancelled", "operation"],
}

_audit = logging.getLogger("craft_suite_api.audit")
# The server logs warnings only; the decisions about writes are logged all the same.
_audit.setLevel(logging.INFO)


def _write_class(route: HTTPRoute) -> str:
    return str(route.extensions.get(CLASS_KEY, "write"))


def _component(route: HTTPRoute, component: Any) -> None:
    """Tag, annotate and widen each tool for governance."""
    if not isinstance(component, Tool):
        return
    klass = _write_class(route)
    read_only = klass == "read"
    component.tags = set(component.tags) | {"backend", klass}
    component.annotations = ToolAnnotations(
        readOnlyHint=read_only,
        destructiveHint=route.method.upper() == "DELETE",
        idempotentHint=route.method.upper() in ("GET", "PUT", "DELETE"),
        openWorldHint=True,
    )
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


async def _refused_write(ctx: Any, name: str, arguments: dict[str, Any]) -> Any:
    """What to answer instead of the write; nothing when it may be sent.

    The gate of the SDK has weighed the call before; a generation waits for nobody.
    """
    if name in GENERATION_WRITES:
        return None
    return await guard_destructive(ctx, name, arguments)


def _withheld(operation: str, result: Any) -> Any:
    """The answer without the fields that the connector keeps back."""
    if operation not in WITHHELD or not isinstance(result.structured_content, dict):
        return result
    kept = withhold_from_answer(operation, result.structured_content)
    return ToolResult(structured_content=kept, meta=result.meta)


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
        if self.refusal is not None:
            return _refusal(name, self.refusal, klass)
        if not self.configured:
            return _refusal(name, BACKEND_NOT_CONFIGURED, klass)
        if klass == "read":
            return _withheld(operation, await call_next(context))
        return await self._write(context, call_next, operation, klass, arguments)

    async def _write(self, context, call_next, operation, klass, arguments):
        name = f"{NAMESPACE}_{tool_names()[operation]}"
        ctx = context.fastmcp_context
        if not self.allow_writes:
            _audit.info(
                "refused",
                extra={"tool": name, "write_class": klass, "reason": WRITES_DISABLED},
            )
            return _refusal(name, WRITES_DISABLED, klass)
        refused = await _refused_write(ctx, name, arguments)
        if isinstance(refused, InputRequiredResult):
            return InputRequiredToolResult(refused)
        if refused is not None:
            _audit.info("unconfirmed", extra={"tool": name, "write_class": klass})
            return ToolResult(structured_content={**refused, "write_class": klass})
        context.message.arguments = _decode_files(operation, arguments)
        _audit.info("sent", extra={"tool": name, "write_class": klass})
        return await call_next(context)
