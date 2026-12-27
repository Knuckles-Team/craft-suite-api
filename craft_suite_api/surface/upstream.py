"""Every tool of the suite apps, declared from the shipped catalogs (CONN-CRAFT-SUITE-API-APPS-R027)."""

from __future__ import annotations

from collections.abc import Iterator

from scion_sdk.surface_contracts import UpstreamTool

from ..app_catalog import app_catalog
from ..app_command_build import catalog_command_tools
from ..upstreams import APPS, NAMESPACES
from .app_effects import EFFECTS

__all__ = ["UPSTREAM_TOOLS"]


def _declared(app: str) -> Iterator[UpstreamTool]:
    """The app's own tools and then its commands, each with its stated effect."""
    namespace = NAMESPACES.get(app, app)
    own = ((t.name, t.description, t.input_schema) for t in app_catalog(app).tools)
    commands = (
        (name.removeprefix(f"{namespace}_"), tool.description, tool.parameters)
        for name, tool in catalog_command_tools(app).items()
    )
    for name, description, schema in (*own, *commands):
        yield UpstreamTool(
            namespace,
            name,
            description or "",
            schema,
            EFFECTS[f"{namespace}_{name}"] == "destructive",
        )


UPSTREAM_TOOLS = tuple(tool for app in APPS for tool in _declared(app))
