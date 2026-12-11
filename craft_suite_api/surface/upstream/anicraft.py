"""The declared anicraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "anicraft",
        "anicraft_commands",
        "Lists the commands anicraft_run accepts: id, label, menu, shortcut, a summary of their params, and whether they change the document.",
        {
            "properties": {
                "filter": {
                    "description": 'Words to look for in the id or label, e.g. "tween" or "export".',
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_document",
        "The open document: stage size and frame rate, scenes, the current scene's layers and keyframes, library symbols, and the current scene, frame, layer and selection.",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_render",
        "A frame of the current scene as a PNG picture, exactly as exported.",
        {
            "properties": {
                "frame": {"minimum": 0, "type": "integer"},
                "scale": {"exclusiveMinimum": 0, "maximum": 4, "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_run",
        "Runs one command (see anicraft_commands) with its params and returns its result, plus the document revision and current frame.",
        {
            "properties": {
                "command": {
                    "description": 'Command id, e.g. "draw.rect".',
                    "type": "string",
                },
                "params": {
                    "description": 'The command\'s params, e.g. {"x": 10, "y": 10, "w": 50, "h": 50}.',
                    "type": "object",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_run_script",
        "Runs commands in order and returns each result.",
        {
            "properties": {
                "steps": {
                    "items": {
                        "properties": {
                            "command": {"type": "string"},
                            "params": {"type": "object"},
                        },
                        "required": ["command"],
                        "type": "object",
                    },
                    "type": "array",
                }
            },
            "required": ["steps"],
            "type": "object",
        },
        False,
    ),
)
