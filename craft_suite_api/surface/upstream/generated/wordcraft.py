"""The generated wordcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "wordcraft",
        "cmd_insert_picture",
        'wordcraft: Pictures (command `insert.picture`). Params: {"path"?: string, "data"?: base64, "width"?: pt, "alt"?: string} Menu: Insert › Illustrations.',
        {
            "additionalProperties": True,
            "properties": {
                "alt": {"type": "string"},
                "data": {},
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                },
                "path": {"type": "string"},
                "width": {"type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_para_heading1",
        "wordcraft: Heading 1 (command `para.heading1`). Params: {} Menu: Home › Styles.",
        {
            "additionalProperties": True,
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_para_style",
        'wordcraft: Apply Style (command `para.style`). Params: {"style": string (name or id)} Menu: Home › Styles.',
        {
            "additionalProperties": True,
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                },
                "style": {"type": "string"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_text_newParagraph",
        "wordcraft: New Paragraph (command `text.newParagraph`). Params: {} Menu: Editing.",
        {
            "additionalProperties": True,
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "type": "object",
        },
        False,
    ),
)
