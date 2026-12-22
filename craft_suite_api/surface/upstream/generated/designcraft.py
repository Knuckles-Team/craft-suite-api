"""The generated designcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "designcraft",
        "cmd_frame_create",
        "designcraft: Create Frame (command `frame.create`). Params: {spread?: index | {kind: doc|parent, index} (a parent spread: index into `parents` of document.inspect), rect: [x0,y0,x1,y1] (spread coords), shape?: rectangle|ellipse|polygon, content?: graphic|text|unassigned, sides?: 6, starInset?: 0–100 (%), text?: string, caret?: bool, vertical?: bool (text: a new vertical story)}",
        {
            "additionalProperties": True,
            "properties": {
                "caret": {"type": "boolean"},
                "content": {},
                "rect": {"type": "array"},
                "shape": {
                    "enum": ["rectangle", "ellipse", "polygon"],
                    "type": "string",
                },
                "sides": {},
                "spread": {},
                "starInset": {"maximum": 100, "minimum": 0, "type": "number"},
                "text": {"type": "string"},
                "vertical": {"type": "boolean"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_object_color",
        'designcraft: Apply Color (command `object.color`). Params: {color: "#rrggbb"|{c,m,y,k}(0..100)|[r,g,b](0..255)|{model: rgb|cmyk|gray, r,g,b|c,m,y,k|k}(0..1), target?: fill|stroke, text?: bool, ids?} — an unnamed colour (not in the Swatches panel until Add to Swatches) on the selection (with nothing selected, the colour of new shapes); `text`: on the selected text, or the text of the selected frames (Formatting Affects Text)',
        {
            "additionalProperties": True,
            "properties": {
                "color": {},
                "ids": {},
                "target": {"enum": ["fill", "stroke"], "type": "string"},
                "text": {"type": "boolean"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_text_exitToFrame",
        "designcraft: Select Frame (command `text.exitToFrame`). Params: {}",
        {"additionalProperties": True, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_text_selectStory",
        "designcraft: Select Story (command `text.selectStory`). Params: {frame, point} — all the text of the story under the point, threaded frames included",
        {
            "additionalProperties": True,
            "properties": {"frame": {}, "point": {}},
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_type_char",
        "designcraft: Character Formatting (command `type.char`). Params: {attrs: {fontFamily?, fontStyle?, size?, leading?: {kind:auto}|{kind:points,value}, tracking?, kerning?, hScale?, vScale?, baselineShift?, fill?, capitalization?, underline?, …}} → null, or, after a fontFamily or fontStyle change, {warnings} naming each font the text now resolves to that isn't available (still applied; a substitute draws the text)",
        {
            "additionalProperties": True,
            "properties": {"attrs": {"type": "object"}},
            "type": "object",
        },
        False,
    ),
)
