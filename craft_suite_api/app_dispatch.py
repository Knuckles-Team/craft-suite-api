"""How each suite app lists and runs its registry commands (R017).

One ``Dispatch`` per app names the app's own (unnamespaced) listing and run
tools and the run tool's argument names. ``dispatch_tool_names`` renders the
namespaced dispatch names the server hides from listings (R018): the command
tools route through them, so a call by name still resolves.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

__all__ = ["COMMAND_TOOL_INFIX", "DISPATCH", "Dispatch", "dispatch_tool_names"]

COMMAND_TOOL_INFIX = "cmd"


@dataclass(frozen=True)
class Dispatch:
    """How one app lists and runs its registry commands.

    ``list_tool``/``run_tool`` are the app's own (unnamespaced) tool names;
    ``id_arg``/``params_arg`` are the run tool's argument names. ``list_args``
    asks the listing for the richest form the app offers. An app whose own
    MCP already serves one tool per command has ``generate=False``: only its
    dispatch tools are hidden. An app whose MCP serves typed tools with no
    dispatch pair names no ``run_tool`` and hides nothing.
    """

    list_tool: str
    run_tool: str | None = None
    id_arg: str = "id"
    params_arg: str = "params"
    list_args: dict[str, Any] = field(default_factory=dict)
    hidden: tuple[str, ...] = ()
    generate: bool = True

    @property
    def dispatch_tools(self) -> tuple[str, ...]:
        if self.run_tool is None:
            return self.hidden
        return (self.run_tool, *self.hidden)


_ID = Dispatch("command_list", "command_run")
#: Per app, as served by each app's ``mcp`` (verified against the shipped
#: binaries by ``craft-suite-probe``).
DISPATCH: dict[str, Dispatch] = {
    "photocraft": _ID,
    "wordcraft": Dispatch("list_commands", "execute", id_arg="command"),
    "pdfcraft": _ID,
    "solidcraft": Dispatch("list_commands", "execute", id_arg="command"),
    "vectorcraft": Dispatch("command_list", "command_run", hidden=("run_command",)),
    "figcraft": Dispatch("list_commands", "run_command", id_arg="command"),
    "effectcraft": Dispatch(
        "command_list",
        "command_run",
        list_args={"schemas": True},
        hidden=("execute_command",),
    ),
    "filmcraft": _ID,
    "soundcraft": Dispatch("list_commands", "execute", id_arg="command"),
    "deckcraft": Dispatch("list_commands", "run_command", id_arg="command"),
    "cadcraft": Dispatch("list_commands", "execute", id_arg="command"),
    "designcraft": Dispatch("list_commands", "execute", id_arg="command"),
    "gridcraft": Dispatch("list_commands", "execute_command", id_arg="command"),
    "lightcraft": Dispatch(
        "command_list", "command_run", hidden=("run_command",), generate=False
    ),
    "materialcraft": _ID,
    "texturecraft": _ID,
    # anicraft's own MCP tools already carry the app prefix, so the
    # namespaced dispatch names are doubled (anicraft_anicraft_run).
    "anicraft": Dispatch("anicraft_commands", "anicraft_run", id_arg="command"),
    # craft-anything serves typed tools (its Essentials plus toolset-managed
    # groups) with no command registry behind a dispatch pair: no command
    # tools are generated and no tool is hidden.
    "craft-anything": Dispatch("list_toolsets", generate=False),
    "mailcraft": Dispatch("list_commands", "execute", id_arg="command"),
}


def dispatch_tool_names(apps: Sequence[str]) -> list[str]:
    """The namespaced dispatch tool names of ``apps``."""
    return [
        f"{app}_{name}"
        for app in apps
        if app in DISPATCH
        for name in DISPATCH[app].dispatch_tools
    ]
