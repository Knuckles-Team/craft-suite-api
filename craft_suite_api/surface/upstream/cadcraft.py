"""The declared cadcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "cadcraft",
        "command_line",
        "Type one line at the CADCraft command line, exactly as a user would at an AutoCAD-style prompt.",
        {
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "execute",
        "Run any command with JSON parameters (no prompts or dialogs).",
        {
            "properties": {"command": {"type": "string"}, "params": {"type": "object"}},
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "find_text",
        "Read the drawing's texts: TEXT, MTEXT (formatting removed), block attributes and multileaders, each with its text, insertion point `at`, height, rotation, style, layer and handle.",
        {
            "properties": {
                "contains": {"type": "string"},
                "layer": {"type": "string"},
                "limit": {"minimum": 0, "type": "integer"},
                "offset": {"minimum": 0, "type": "integer"},
                "window": {
                    "items": {
                        "items": {"type": "number"},
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array",
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "inspect_drawing",
        "Summary of the active drawing: entity counts, extents, layers, styles, blocks, layouts, selection, undo history and (optionally) entities with handles and geometry.",
        {
            "properties": {
                "entities": {"type": "boolean"},
                "limit": {"type": "integer"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "list_commands",
        "List commands with ids, labels, menu paths, aliases and parameter docs.",
        {"properties": {"filter": {"type": "string"}}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "new_drawing",
        "Create a new drawing (imperial by default, or metric).",
        {"properties": {"metric": {"type": "boolean"}}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "query_entities",
        "Entities filtered by type (Line, Circle, Polyline…), layer, current selection (selected:true; active space only) and/or a window [[x0,y0],[x1,y1]] (objects whose geometry is inside or crosses it; crossing:false = entirely inside).",
        {
            "properties": {
                "crossing": {"type": "boolean"},
                "layer": {"type": "string"},
                "limit": {"minimum": 0, "type": "integer"},
                "offset": {"minimum": 0, "type": "integer"},
                "selected": {"type": "boolean"},
                "type": {"type": "string"},
                "window": {
                    "items": {
                        "items": {"type": "number"},
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array",
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "save",
        "Save the drawing (DXF or DWG by extension).",
        {"properties": {"path": {"type": "string"}}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "script",
        "Run a multi-line script (like an AutoCAD .",
        {
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
)
