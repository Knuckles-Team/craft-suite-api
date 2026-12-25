"""The backend API as one typed tool per operation (CONN-CRAFT-SUITE-API-R007).

fastmcp's OpenAPI provider turns the generated description
(``backend_openapi.json``, built by ``scripts/generate_backend_tools.py``)
into tools named ``craft_suite_<operationId>``. They run on a sub-server
mounted into the connector server, so the governance middleware in
:mod:`craft_suite_api.backend_governance` sees only backend calls, never
the app upstreams.

This module builds that sub-server and keeps the backend tier's public
names: the namespace, the tool names, the operation classes and the
governance gate (CONN-CRAFT-SUITE-API-R011).
"""

from __future__ import annotations

import warnings
from typing import Any

from fastmcp import FastMCP
from fastmcp.server.providers.openapi import OpenAPIProvider

from .backend_catalog import (
    CLASS_KEY,
    NAMESPACE,
    backend_document,
    file_parts,
    operation_classes,
    operation_count,
    operation_id,
    tool_names,
)
from .backend_governance import (
    CONFIRM_PARAMETER,
    WRITES_DISABLED,
    BackendGovernance,
    Gate,
    _component,
)
from .error_authority import BACKEND_CONFIG_INVALID

__all__ = [
    "BACKEND_CONFIG_INVALID",
    "CLASS_KEY",
    "CONFIRM_PARAMETER",
    "NAMESPACE",
    "WRITES_DISABLED",
    "BackendGovernance",
    "backend_document",
    "build_backend_server",
    "Gate",
    "file_parts",
    "operation_classes",
    "operation_count",
    "operation_id",
    "tool_names",
]


def build_backend_server(client: Any, gate: Gate) -> FastMCP:
    """The sub-server holding one tool per backend operation."""
    with warnings.catch_warnings():
        # The SDK's governed client is an httpx client; fastmcp accepts it.
        warnings.filterwarnings("ignore", message=".*httpx.AsyncClient.*deprecated")
        provider = OpenAPIProvider(
            backend_document(),
            client=client,
            mcp_component_fn=_component,
            mcp_names=tool_names(),
        )
    # The connector server writes the references out; twice would cost every listing.
    server = FastMCP("craft-suite-backend", dereference_schemas=False)
    server.add_provider(provider)
    server.add_middleware(BackendGovernance(gate))
    return server
