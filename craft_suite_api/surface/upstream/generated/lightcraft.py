"""The generated lightcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "lightcraft",
        "cmd_develop_wb",
        "White Balance (command `develop.wb`). Params: {mode: asShot|auto|daylight|cloudy|shade|tungsten|fluorescent|flash|custom, temp?, tint?}.",
        {"additionalProperties": True, "type": "object"},
        False,
    ),
)
