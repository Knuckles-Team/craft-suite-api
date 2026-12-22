"""The generated soundcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "soundcraft",
        "cmd_clip_gain",
        "soundcraft: Clip Gain (command `clip.gain`). Params: {clips?, db | delta_db}",
        {
            "additionalProperties": True,
            "properties": {"clips": {}, "db": {}},
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "cmd_edit_fades_create",
        "soundcraft: Create... (command `edit.fades_create`). Params: {shape?: linear|equal power|s-curve|exponential|logarithmic, tracks?, start?, end?} or {clip: id, side: in|out, length: samples, shape?, curvature?: -1..1} Menu: Edit > Fades.",
        {
            "additionalProperties": True,
            "properties": {"end": {}, "shape": {}, "start": {}, "tracks": {}},
            "type": "object",
        },
        False,
    ),
)
