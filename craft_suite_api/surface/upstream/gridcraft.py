"""The declared gridcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "gridcraft",
        "create_table",
        "Format a range as an Excel table (structured references, banded rows, filter buttons).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "header": {
                    "description": "First row holds headers (default true)",
                    "type": "boolean",
                },
                "name": {
                    "description": "Table name (default Table1, Table2…)",
                    "type": "string",
                },
                "range": {
                    "description": 'Range including the header row, e.g. "A1:D20"',
                    "type": "string",
                },
                "style": {
                    "description": 'Table style, e.g. "TableStyleMedium2" (default), "TableStyleLight9"',
                    "type": "string",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["range"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "evaluate_formula",
        "Evaluate a formula against the active sheet WITHOUT changing any cell, e.",
        {
            "additionalProperties": False,
            "properties": {
                "cell": {
                    "description": "Evaluate as if in this cell (default: active cell)",
                    "type": "string",
                },
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "formula": {
                    "description": "Formula text, with or without the leading =",
                    "type": "string",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["formula"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "execute_command",
        "Run ANY GridCraft command by id with JSON params — every ribbon/menu action is a command.",
        {
            "additionalProperties": False,
            "properties": {
                "command": {
                    "description": 'Command id, e.g. "cell.set", "home.fillColor", "insert.chart"',
                    "type": "string",
                },
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "params": {
                    "description": "Command parameters (see the `params` field of list_commands); omit or {} for defaults",
                    "type": "object",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "list_commands",
        "List GridCraft commands: id, label, ribbon path, shortcut, a parameter description (`params`) and whether it can run right now.",
        {
            "additionalProperties": False,
            "properties": {
                "search": {
                    "description": "Case-insensitive substring matched against id, label and ribbon path",
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "list_functions",
        "List worksheet functions: name, category, signature and description.",
        {
            "additionalProperties": False,
            "properties": {
                "category": {
                    "description": 'Category, e.g. "Math & Trig", "Lookup & Reference"',
                    "type": "string",
                },
                "search": {
                    "description": "Substring of the name or description",
                    "type": "string",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "new_workbook",
        'Create a new workbook and make it active: blank, or a built-in sample ("budget", "sales", "grades").',
        {
            "additionalProperties": False,
            "properties": {
                "sample": {
                    "description": "Sample workbook",
                    "enum": ["budget", "sales", "grades"],
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "open_workbook",
        "Open a workbook file (.",
        {
            "additionalProperties": False,
            "properties": {"path": {"description": "File path", "type": "string"}},
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "read_range",
        "Read cell values from a range as rows (2-D array).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "formatted": {
                    "description": "Return display text with number formats applied",
                    "type": "boolean",
                },
                "formulas": {
                    "description": "Return formulas instead of computed values for formula cells",
                    "type": "boolean",
                },
                "range": {
                    "description": 'A1-style range, e.g. "A1:D10", "B:B", "Sheet2!A1:C3"',
                    "type": "string",
                },
                "sheet": {
                    "description": "Sheet name (default: the active sheet)",
                    "type": "string",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "write_range",
        "Write a 2-D array of values starting at the top-left cell of `range` (rows of cells).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "parse": {
                    "description": 'Read strings not starting with = like typed input, so "05.04.2026" becomes a date (default true); false stores them as the text they are, and "" clears the cell',
                    "type": "boolean",
                },
                "range": {
                    "description": 'Top-left cell or range, e.g. "A1" or "Sheet2!B3"',
                    "type": "string",
                },
                "values": {
                    "description": "Rows of cell values",
                    "items": {
                        "items": {"type": ["string", "number", "boolean", "null"]},
                        "type": "array",
                    },
                    "type": "array",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["range", "values"],
            "type": "object",
        },
        False,
    ),
)
