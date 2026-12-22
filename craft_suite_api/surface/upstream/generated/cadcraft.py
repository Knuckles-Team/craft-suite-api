"""The generated cadcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "cadcraft",
        "cmd_dimlinear",
        "cadcraft: Linear (command `dimlinear`). Params: {p1, p2, at, rotation? (degrees; default: horizontal/vertical from `at`), text?} | {object: hex, at} (associative) Menu: Dimension > Linear.",
        {
            "additionalProperties": True,
            "properties": {"at": {}, "p1": {}, "p2": {}, "rotation": {}, "text": {}},
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_layer_new",
        "cadcraft: New Layer (command `layer.new`). Params: {name, color?, linetype?, lineweight? (mm), current?: bool}",
        {
            "additionalProperties": True,
            "properties": {
                "color": {},
                "current": {"type": "boolean"},
                "linetype": {},
                "lineweight": {},
                "name": {},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_pline",
        "cadcraft: Polyline (command `pline`). Params: {vertices: [[x,y] | {p:[x,y], bulge, startWidth, endWidth}], closed?, width?} Menu: Draw > Polyline.",
        {
            "additionalProperties": True,
            "properties": {"closed": {}, "vertices": {"type": "array"}, "width": {}},
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_text",
        "cadcraft: Single Line Text (command `text`). Params: {at, text, height?, rotation? (degrees), justify?: L|C|R|M|TL|TC|TR|ML|MC|MR|BL|BC|BR} Menu: Draw > Text > Single Line Text.",
        {
            "additionalProperties": True,
            "properties": {
                "at": {},
                "height": {},
                "justify": {
                    "enum": [
                        "L",
                        "C",
                        "R",
                        "M",
                        "TL",
                        "TC",
                        "TR",
                        "ML",
                        "MC",
                        "MR",
                        "BL",
                        "BC",
                        "BR",
                    ],
                    "type": "string",
                },
                "rotation": {},
                "text": {},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_zoom_extents",
        "cadcraft: Zoom Extents (command `zoom.extents`). Menu: View > Zoom > Extents.",
        {"additionalProperties": True, "properties": {}, "type": "object"},
        False,
    ),
)
