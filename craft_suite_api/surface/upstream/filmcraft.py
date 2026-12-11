"""The declared filmcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "filmcraft",
        "command_list",
        "List every command (id, label, menu path, shortcut, parameter doc, enabled now).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "enabled_only": {
                    "default": None,
                    "description": "Only commands that can run right now.",
                    "type": ["boolean", "null"],
                },
                "filter": {
                    "default": None,
                    "description": "Only commands whose id or label contains this text (case-insensitive).",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "command_run",
        "Run a command by id with JSON params, e.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "id": {
                    "description": "Command id, e.g. `sequence.addEdit`, `timeline.trim`, `effects.apply`, `file.import`.",
                    "type": "string",
                },
                "params": {
                    "default": None,
                    "description": "Parameters object (see `params` in `command_list`).",
                },
            },
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "doc_inspect",
        "The project as JSON: the tree (as project_inspect) plus the active sequence (as sequence_inspect; null when there is none).",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "media_import",
        "Import media files by absolute path (MP4/MOV, WAV/MP3/FLAC/AIFF/Ogg, PNG/JPEG/…).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "bin": {
                    "default": None,
                    "description": "Bin ID to import into (optional).",
                    "format": "uint64",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "image_sequence": {
                    "default": None,
                    "description": "Import numbered stills as an image sequence (optional, default false).",
                    "type": ["boolean", "null"],
                },
                "paths": {
                    "description": "Absolute paths to media files (MP4/MOV, WAV/MP3/FLAC/AIFF/Ogg, PNG/JPEG/…).",
                    "items": {"type": "string"},
                    "type": "array",
                },
            },
            "required": ["paths"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "project_inspect",
        "Project tree (bins and items with ids, types, durations), active sequence, source clip.",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "render_frame",
        "Render the active sequence's frame (at `seconds` or the playhead) and return it as PNG.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "max_side": {
                    "default": None,
                    "description": "Longest side of the PNG (default 960).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "seconds": {
                    "default": None,
                    "description": "Timeline time in seconds (default: the playhead).",
                    "format": "double",
                    "type": ["number", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "sequence_inspect",
        "The active sequence as JSON: settings, tracks, clips (ids, start/duration in ticks and frames, effects), transitions, markers, in/out, playhead, selection.",
        {"properties": {}, "type": "object"},
        False,
    ),
)
