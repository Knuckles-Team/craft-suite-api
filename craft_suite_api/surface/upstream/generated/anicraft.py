"""The generated anicraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "anicraft",
        "cmd_doc_set_stage",
        'anicraft: Document Settings (command `doc.set_stage`). Params: {width?, height?, fps?, background?: "#rrggbb"} Menu: Modify.',
        {
            "additionalProperties": True,
            "properties": {"background": {}, "fps": {}, "height": {}, "width": {}},
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "cmd_draw_ellipse",
        "anicraft: Oval (command `draw.ellipse`). Params: {x, y, w, h, fill?, stroke?, stroke_width?, profile?, cap?, join?, style?, dash?, object?}",
        {
            "additionalProperties": True,
            "properties": {
                "cap": {},
                "dash": {},
                "fill": {},
                "h": {},
                "join": {},
                "object": {},
                "profile": {},
                "stroke": {},
                "stroke_width": {},
                "style": {},
                "w": {},
                "x": {},
                "y": {},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "cmd_draw_rect",
        "anicraft: Rectangle (command `draw.rect`). Params: {x, y, w, h, radius?, fill?, stroke?, stroke_width?, profile?, cap?, join?, style?, dash?, object?}",
        {
            "additionalProperties": True,
            "properties": {
                "cap": {},
                "dash": {},
                "fill": {},
                "h": {},
                "join": {},
                "object": {},
                "profile": {},
                "radius": {},
                "stroke": {},
                "stroke_width": {},
                "style": {},
                "w": {},
                "x": {},
                "y": {},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "cmd_file_export_png",
        "anicraft: Export Frame as PNG… (command `file.export_png`). Params: {path, frame? (in the current scene), scale?} Menu: File/Export.",
        {
            "additionalProperties": True,
            "properties": {"frame": {}, "path": {}, "scale": {}},
            "type": "object",
        },
        True,
    ),
)
