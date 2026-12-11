"""The declared designcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "designcraft",
        "batch",
        "Run several commands in order, stopping at the first error.",
        {
            "additionalProperties": False,
            "properties": {
                "commands": {
                    "description": "Commands to run in order",
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "command": {"description": "Command id", "type": "string"},
                            "params": {
                                "description": "Command parameters (see the `params` field of list_commands)",
                                "type": "object",
                            },
                        },
                        "required": ["command"],
                        "type": "object",
                    },
                    "minItems": 1,
                    "type": "array",
                },
                "script": {
                    "description": "Alternative to `commands`: lines of `command.id {json params}` (# comments allowed)",
                    "type": "string",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "execute",
        "Run any DesignCraft command by id with JSON params (ids and params from list_commands).",
        {
            "additionalProperties": False,
            "properties": {
                "command": {
                    "description": "Command id, e.g. frame.create",
                    "type": "string",
                },
                "params": {
                    "description": "Command parameters (see the `params` field of list_commands)",
                    "type": "object",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "get_story",
        "Full text of a story plus its length, frames, paragraph count, line count and overset position (length and positions are UTF-8 byte offsets, the unit text.",
        {
            "additionalProperties": False,
            "properties": {
                "frame": {
                    "description": "Text frame id",
                    "minimum": 0,
                    "type": "integer",
                },
                "story": {"description": "Story id", "minimum": 0, "type": "integer"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "inspect_document",
        "Summary of the active document: settings, pages (index, name, bounds, margins, columns), spreads with items (id, kind, bounds, fill, stroke, story), stories (id, frames, length in UTF-8 bytes, overset, preview), layers, paragraph/character styles, swatches, selection, active tool.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "designcraft",
        "list_commands",
        "List DesignCraft commands: id, label, menu path, shortcut, parameter description and whether it can run right now.",
        {
            "additionalProperties": False,
            "properties": {
                "enabledOnly": {
                    "description": "Only commands that can run right now",
                    "type": "boolean",
                },
                "filter": {
                    "description": 'Case-insensitive substring matched against id, label and menu path (e.g. "frame", "style", "Layout")',
                    "type": "string",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "new_document",
        "Create a new document and make it active.",
        {
            "additionalProperties": False,
            "properties": {
                "bleed": {
                    "anyOf": [
                        {"type": "number"},
                        {"items": {"type": "number"}, "type": "array"},
                    ],
                    "description": "Bleed on all sides (pt) or [top, bottom, inside, outside]",
                },
                "columns": {
                    "description": "Column count",
                    "minimum": 1,
                    "type": "integer",
                },
                "facingPages": {
                    "description": "Facing pages (spreads)",
                    "type": "boolean",
                },
                "gutter": {"description": "Column gutter (pt)", "type": "number"},
                "height": {"description": "Page height (pt)", "type": "number"},
                "intent": {
                    "description": "Document intent",
                    "enum": ["print", "web", "mobile"],
                    "type": "string",
                },
                "margins": {
                    "anyOf": [{"type": "number"}, {"type": "object"}],
                    "description": "Uniform margin (pt) or {top, bottom, inside, outside}",
                },
                "pages": {
                    "description": "Number of pages",
                    "minimum": 1,
                    "type": "integer",
                },
                "preset": {
                    "description": 'Page size preset, e.g. "Letter", "A4", "Tabloid"',
                    "type": "string",
                },
                "primaryTextFrame": {
                    "description": "Put a primary text frame on the parent page",
                    "type": "boolean",
                },
                "sample": {
                    "description": "Open the sample magazine instead",
                    "type": "boolean",
                },
                "slug": {
                    "anyOf": [
                        {"type": "number"},
                        {"items": {"type": "number"}, "type": "array"},
                    ],
                    "description": "Slug on all sides (pt) or [top, bottom, inside, outside]",
                },
                "startPage": {
                    "description": "Number of the first page",
                    "minimum": 1,
                    "type": "integer",
                },
                "title": {"description": "Document title", "type": "string"},
                "units": {
                    "description": 'Ruler units, e.g. "points", "picas", "millimeters"',
                    "type": "string",
                },
                "width": {"description": "Page width (pt)", "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "open_document",
        "Open a .",
        {
            "additionalProperties": False,
            "properties": {"path": {"description": "File path", "type": "string"}},
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "place_image",
        "Place an image (PNG, JPEG, WebP, GIF, TIFF) from a file `path` or `base64` data.",
        {
            "additionalProperties": False,
            "properties": {
                "base64": {
                    "description": "Image bytes, base64 (alternative to path)",
                    "type": "string",
                },
                "frame": {
                    "description": "Frame id to place into",
                    "minimum": 0,
                    "type": "integer",
                },
                "name": {"description": "Name for base64 images", "type": "string"},
                "path": {"description": "Image file path", "type": "string"},
                "spread": {
                    "description": "Spread index for a new frame (default 0)",
                    "minimum": 0,
                    "type": "integer",
                },
                "width": {
                    "description": "Width of the new frame (pt); height follows the aspect ratio",
                    "type": "number",
                },
                "x": {
                    "description": "Left of the new frame (spread pt)",
                    "type": "number",
                },
                "y": {
                    "description": "Top of the new frame (spread pt)",
                    "type": "number",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "set_story_text",
        "Replace the whole text of a story (keeps the first paragraph's and character's formatting).",
        {
            "additionalProperties": False,
            "properties": {
                "frame": {
                    "description": "Text frame id",
                    "minimum": 0,
                    "type": "integer",
                },
                "story": {"description": "Story id", "minimum": 0, "type": "integer"},
                "text": {"description": "New text", "type": "string"},
            },
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
)
