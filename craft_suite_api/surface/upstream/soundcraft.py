"""The declared soundcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "soundcraft",
        "bounce_mix",
        "Render the mix to an audio file.",
        {
            "properties": {
                "bit_depth": {"type": "string"},
                "end": {},
                "format": {
                    "enum": ["wav", "wave", "bwf", "aif", "aiff", "flac"],
                    "type": "string",
                },
                "normalize": {"type": "boolean"},
                "path": {"type": "string"},
                "start": {},
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "execute",
        "Run one command by id with JSON params.",
        {
            "properties": {"command": {"type": "string"}, "params": {"type": "object"}},
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "import_audio",
        "Import an audio file (WAV, AIFF, FLAC, MP3, OGG, AAC/M4A, ALAC, CAF) onto a new or existing track.",
        {
            "properties": {
                "at": {},
                "path": {"type": "string"},
                "track": {"type": ["string", "integer"]},
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "inspect_session",
        "The whole session as JSON: tracks (clips, inserts, sends, automation), busses, markers, groups, selection, transport.",
        {
            "properties": {"detail": {"enum": ["summary", "full"], "type": "string"}},
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "list_commands",
        "List SoundCraft commands (id, label, menu path, shortcut, params doc, enabled).",
        {
            "properties": {
                "filter": {"description": "substring of id or label", "type": "string"}
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "new_session",
        "Start a new session (optionally the built-in demo).",
        {
            "properties": {
                "name": {"type": "string"},
                "sample_rate": {"type": "integer"},
                "template": {"enum": ["blank", "demo"], "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "save_session",
        "Save the session (path required the first time; replace: true to save over another existing file).",
        {
            "properties": {"path": {"type": "string"}, "replace": {"type": "boolean"}},
            "required": [],
            "type": "object",
        },
        False,
    ),
)
