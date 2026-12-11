"""The declared pdfcraft upstream tools, in served order (part 2)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "pdfcraft",
        "ocr_recognize",
        "Scan & OCR ▸ Recognize text: render pages, read the words in them and add them as invisible text over the page image, so scanned pages become searchable and selectable (a searchable image; the image is not changed).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "dpi": {
                    "description": "Resolution pages are read at (default 300; a scanned page is read at most at its own resolution).",
                    "maximum": 600,
                    "minimum": 72,
                    "type": "number",
                },
                "language": {
                    "description": "Document language (default en).",
                    "enum": ["en"],
                    "type": "string",
                },
                "pages": {
                    "description": "1-based page numbers to recognise (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "skip_text_pages": {
                    "description": "Leave pages that already contain text alone (default true). false also reads pictures on such pages, without adding their text again.",
                    "type": "boolean",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "ocr_status",
        "Whether text recognition is available (its models are installed: release packages include them; a source build fetches them with `cargo xtask models`; PDFCRAFT_MODELS overrides), where it looks for them, and the languages it reads.",
        {
            "additionalProperties": False,
            "properties": {},
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "page_extract",
        "Copy pages into a new PDF (links, bookmarks, fields and layers that belong to them come along).",
        {
            "additionalProperties": False,
            "properties": {
                "delete": {"type": "boolean"},
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "open": {
                    "description": "Also open the result as a new document (default: only when out is omitted).",
                    "type": "boolean",
                },
                "out": {
                    "description": "File to write. Omit to open the result as a new unsaved document instead.",
                    "type": "string",
                },
                "out_dir": {"type": "string"},
                "pages": {
                    "description": "1-based page numbers to extract.",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "separate": {"type": "boolean"},
            },
            "required": ["doc", "pages"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "redact_apply",
        "Apply the redaction marks (all, or those on pages): text, images, vectors, comments and form fields under them are removed for good and boxes are drawn in their place.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers whose marks to apply (default: all).",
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
        "redact_mark",
        "Mark content for redaction (nothing is removed until redact_apply).",
        {
            "additionalProperties": False,
            "properties": {
                "author": {"type": "string"},
                "case_sensitive": {
                    "description": "Match letter case for find or words (default false).",
                    "type": "boolean",
                },
                "code_set": {"enum": ["foia", "privacy-act"], "type": "string"},
                "codes": {
                    "description": 'Redaction codes from code_set, e.g. ["(b)(6)"].',
                    "items": {"type": "string"},
                    "minItems": 1,
                    "type": "array",
                },
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "fill": {"description": "#RRGGBB or a colour name.", "type": "string"},
                "find": {"minLength": 1, "type": "string"},
                "overlay": {"type": "string"},
                "page": {
                    "description": "Single page to mark; mutually exclusive with pages.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to search or mark (default: all); mutually exclusive with page, and not valid with rect.",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "pattern": {
                    "enum": ["phone", "email", "credit-card", "ssn", "date"],
                    "type": "string",
                },
                "rect": {
                    "items": {"type": "number"},
                    "maxItems": 4,
                    "minItems": 4,
                    "type": "array",
                },
                "whole_pages": {"type": "boolean"},
                "whole_words": {
                    "description": "Match whole words for find or words (default false).",
                    "type": "boolean",
                },
                "words": {
                    "items": {"minLength": 1, "type": "string"},
                    "maxItems": 1000,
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
        "text_extract",
        "Extract the text of some or all pages, in reading order.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to extract (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "rect": {
                    "description": "Column select: [x0, y0, x1, y1] in points from the top-left of the displayed page; a glyph counts when its centre is inside.",
                    "items": {"type": "number"},
                    "maxItems": 4,
                    "minItems": 4,
                    "type": "array",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
)
