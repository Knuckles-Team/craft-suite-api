"""The declared lightcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "lightcraft",
        "command_batch",
        "Run several commands in order: {steps: [{id, params?",
        {
            "additionalProperties": False,
            "properties": {
                "steps": {
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "id": {"type": "string"},
                            "params": {"additionalProperties": True, "type": "object"},
                        },
                        "required": ["id"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "stop_on_error": {
                    "description": "Stop at the first failing step (default true)",
                    "type": "boolean",
                },
            },
            "required": ["steps"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "command_list",
        "Every command (engine + UI when connected) with id, label, menu, shortcut, parameter doc and whether it is enabled now.",
        {
            "additionalProperties": False,
            "properties": {
                "enabled_only": {
                    "description": "Only commands that are enabled now",
                    "type": "boolean",
                },
                "filter": {
                    "description": "Only commands whose id or label contains this text (case-insensitive)",
                    "type": "string",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "get_develop",
        "The full develop settings JSON of a photo (white balance, light, color, curves, mixer, grading, effects, crop, masks, spots…).",
        {
            "additionalProperties": False,
            "properties": {
                "id": {
                    "description": "Photo id (default: the active photo). Reads without changing the selection.",
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "import",
        "Add image/raw files to the library.",
        {
            "additionalProperties": False,
            "properties": {
                "album": {
                    "description": "Also add to this album id",
                    "type": "integer",
                },
                "destination": {
                    "description": "Copy or move: destination folder",
                    "type": "string",
                },
                "mode": {
                    "description": "add (default) = reference the files in place; copy = copy them into `destination` (default: the library's Originals/); move = as copy, then each original and its XMP sidecars are removed from the source once the copy is verified and catalogued (duplicates and failures keep their sources; `kept` lists sources left in place and why; undo leaves the moved files at the destination)",
                    "enum": ["add", "copy", "move"],
                    "type": "string",
                },
                "onDeleted": {
                    "description": "A file that is in Recently Deleted: restore (default) = bring the photo back with its edits (`restored` lists it; relinked to the file when its own is gone); skip = leave it there (the duplicate is reported with existingDeleted); fresh = delete the trashed record and import the file as a new photo",
                    "enum": ["restore", "skip", "fresh"],
                    "type": "string",
                },
                "organize": {
                    "description": "Copy or move: folders inside the destination — date (YYYY/YYYY-MM-DD, default), month (YYYY/YYYY-MM), flat, or a folder template such as {date:%Y}/{date:%Y%m%d} (→ 2026/20260114; the template's / make the levels, tokens as for rename; relative, no ..). Dated by capture time, else the import time",
                    "type": "string",
                },
                "paths": {
                    "description": "Files and/or folders",
                    "items": {"type": "string"},
                    "type": "array",
                },
                "rename": {
                    "description": "Copy or move: file-name template, e.g. {date:%Y%m%d_%H%M%S}_{seq:3} (run_command photo.renameTokens lists the tags); the extension is kept",
                    "type": "string",
                },
            },
            "required": ["paths"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "list_commands",
        "Every command (engine + UI when connected) with id, label, menu, shortcut, parameter doc and whether it is enabled now.",
        {
            "additionalProperties": False,
            "properties": {
                "filter": {
                    "description": "Only commands whose id or label contains this text (case-insensitive)",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "list_controls",
        "Every develop slider (id like `light.",
        {
            "additionalProperties": False,
            "properties": {
                "section": {
                    "description": "Only this section (e.g. light, color, effects, detail)",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "query_photos",
        "List photos (id, file name, size, rating, flag, edited…).",
        {
            "additionalProperties": False,
            "properties": {
                "filter": {
                    "additionalProperties": True,
                    "description": 'Catalog Filter JSON (e.g. {"minRating": 3})',
                    "type": "object",
                },
                "limit": {"description": "Default 200", "type": "integer"},
                "offset": {"type": "integer"},
                "sort": {"additionalProperties": True, "type": "object"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "select_photos",
        "Set the selection; the active photo (the one develop tools edit) is `active` or the first id.",
        {
            "additionalProperties": False,
            "properties": {
                "active": {"type": "integer"},
                "ids": {
                    "description": "Photo ids",
                    "items": {"type": "integer"},
                    "type": "array",
                },
                "mode": {
                    "enum": ["replace", "add", "toggle", "range"],
                    "type": "string",
                },
            },
            "required": ["ids"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "set_develop",
        "Edit a photo (one undo step each for values and settings).",
        {
            "additionalProperties": False,
            "properties": {
                "id": {
                    "description": "Photo id (default: the active photo). Makes that photo active first.",
                    "type": "integer",
                },
                "label": {
                    "description": "History label for `settings`",
                    "type": "string",
                },
                "settings": {
                    "additionalProperties": True,
                    "description": "Partial DevelopSettings JSON to merge",
                    "type": "object",
                },
                "values": {
                    "additionalProperties": {"type": "number"},
                    "description": "controlId → value",
                    "type": "object",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
)
