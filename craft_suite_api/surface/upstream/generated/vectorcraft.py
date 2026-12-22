"""The generated vectorcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "vectorcraft",
        "cmd_file_new",
        'vectorcraft: New… (command `file.new`). Params: {preset?: a name from file.newPresets (start from it; the other params change it), name?|title?: document name (default Untitled-N), width?: pt=612|"210 mm", height?: pt=792, units?: "Pixels"|"Points"|"Picas"|"Inches"|"Millimeters"|"Centimeters"|"Feet"|"Yards"|"Meters"|"Feet & Inches" (default: prefs unitsGeneral, as print presets; screen presets: Pixels), orientation?: "portrait"|"landscape" (swaps width and height to match), artboards?: n (1–1000), artboardLayout?: {layout?: "gridByRow"|"gridByColumn"|"row"|"column", columns?: n (default: all in one row), spacing?: pt=20, rightToLeft?: bool}, bleed?: pt|[top, bottom, left, right]|{top?, …} (0–72 pt), backgroundContents?: "transparent"|"white" (a white artboard background, not an object), colorMode?: "rgb"|"cmyk" (a CMYK document starts with CMYK swatches and stores the colours applied to it as CMYK), rasterEffectsPpi?: 72|150|300 (1–2400), previewMode?: "default"|"pixel"|"overprint" (o…',
        {
            "additionalProperties": True,
            "properties": {
                "artboardLayout": {"type": "object"},
                "artboards": {},
                "backgroundContents": {
                    "enum": ["transparent", "white"],
                    "type": "string",
                },
                "bleed": {},
                "colorMode": {"enum": ["rgb", "cmyk"], "type": "string"},
                "height": {"default": 792, "type": "number"},
                "name": {},
                "orientation": {"enum": ["portrait", "landscape"], "type": "string"},
                "preset": {},
                "previewMode": {
                    "enum": ["default", "pixel", "overprint"],
                    "type": "string",
                },
                "rasterEffectsPpi": {},
                "units": {},
                "width": {},
            },
            "type": "object",
        },
        False,
    ),
)
