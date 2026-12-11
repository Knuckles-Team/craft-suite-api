"""The declared pdfcraft upstream tools, in served order (part 1)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "pdfcraft",
        "bookmark_add",
        "Add a bookmark that goes to a page, under a parent bookmark (or at the top level), at a position.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "left": {
                    "description": "Points from the left of the displayed page.",
                    "maximum": 1000000,
                    "minimum": -1000000,
                    "type": "number",
                },
                "page": {"minimum": 1, "type": "integer"},
                "parent": {
                    "description": "Parent bookmark (omit for the top level): 1-based positions from the top level, e.g. [2, 1] = the first child of the second bookmark.",
                    "items": {"minimum": 1, "type": "integer"},
                    "type": "array",
                },
                "position": {
                    "description": "1-based position among the parent's children (default: last).",
                    "minimum": 1,
                    "type": "integer",
                },
                "title": {"minLength": 1, "type": "string"},
                "top": {
                    "description": "Points from the top of the displayed page.",
                    "maximum": 1000000,
                    "minimum": -1000000,
                    "type": "number",
                },
            },
            "required": ["doc", "title", "page"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "bookmark_list",
        "The bookmarks in outline order, one page at a time: each with its path (1-based, as the other bookmark tools take it), title, target page and open state, its colour ([r, g, b], 0-1) and bold or italic style when it has them, and its children on the same page.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "limit": {
                    "description": "Bookmarks in the page (default 100)",
                    "maximum": 1000,
                    "minimum": 1,
                    "type": "integer",
                },
                "offset": {
                    "description": "Where the page starts, counted from 0 (the previous page's next)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "bookmark_set_page",
        "Point a bookmark at another page.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "page": {"minimum": 1, "type": "integer"},
                "path": {
                    "description": "The bookmark: 1-based positions from the top level, e.g. [2, 1] = the first child of the second bookmark.",
                    "items": {"minimum": 1, "type": "integer"},
                    "type": "array",
                },
            },
            "required": ["doc", "path", "page"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "command_list",
        "Every registered PdfCraft command with its menu, shortcut, whether it is enabled now, and the tool that automates it.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "enabled_only": {"type": "boolean"},
                "filter": {"type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "command_run",
        "Run a registry command through its headless tool.",
        {
            "additionalProperties": False,
            "properties": {"id": {"type": "string"}, "params": {"type": "object"}},
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "doc_audit_redactions",
        "Find faux redactions: opaque filled rectangles painted over text that is still extractable, and /Redact annotations that were marked but never applied.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                }
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "doc_export_text",
        "Write the reading-order text of pages to a .",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to export (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "path": {"type": "string"},
            },
            "required": ["doc", "path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "doc_inspect",
        "With doc, return doc_info; otherwise return information for every open document (empty documents array when none are open).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "form_detect_fields",
        "Prepare a form ▸ automatic field detection: find the blanks a printed form asks to be filled (underscore runs, lines, empty boxes, rows of comb boxes, small squares for check boxes; on scanned pages read from the pixels) and name each field from its label.",
        {
            "additionalProperties": False,
            "properties": {
                "add": {"type": "boolean"},
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to look at (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "form_fields",
        "Every interactive form field: name, type (text, checkbox, radio, combo, list, button, signature), value, options, page, rect (top-left-origin points) and rotation (0, 90, 180 or 270 degrees counterclockwise), read-only and required flags.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                }
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "form_fill",
        "Set several fields at once (one undo step).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "values": {"description": "Field name → value.", "type": "object"},
            },
            "required": ["doc", "values"],
            "type": "object",
        },
        False,
    ),
)
