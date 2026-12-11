"""The declared wordcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "wordcraft",
        "execute",
        "Run one command by id with params, e.",
        {
            "properties": {
                "command": {"description": "Command id", "type": "string"},
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "params": {"description": "Command parameters", "type": "object"},
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "get_text",
        "Body text with tracked deletions omitted.",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "inspect_document",
        "Structure: blocks with text, styles, formatting runs, lists, tables, sections, parts, selection, pages.",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "list_commands",
        "Every WordCraft command: id, label, ribbon location, shortcut and params.",
        {
            "properties": {
                "query": {
                    "description": "Case-insensitive filter on id/label/location",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "new_document",
        "Start a document: blank, sample, letter, resume or report.",
        {
            "properties": {
                "template": {
                    "description": "blank|sample|letter|resume|report",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "open_document",
        "Open a .",
        {
            "properties": {
                "password": {
                    "description": "Password, if the file is protected",
                    "type": "string",
                },
                "path": {"description": "File path", "type": "string"},
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "save_document",
        "Save (format from the extension: docx, pdf, odt, rtf, html, md, tex, txt, png).",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "path": {
                    "description": "File path; omit to save in place",
                    "type": "string",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "select_text",
        "Select the n-th occurrence of some text.",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "occurrence": {"description": "1-based", "type": "number"},
                "text": {"description": "Text to find", "type": "string"},
            },
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "type_text",
        "Type at the caret (replacing the selection).",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "paragraphs": {"type": "boolean"},
                "text": {"description": "Text", "type": "string"},
            },
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
)
