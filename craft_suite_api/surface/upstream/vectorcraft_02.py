"""The declared vectorcraft upstream tools, in served order (part 2)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "vectorcraft",
        "inspect_document",
        "Summary of the active document: artboards, layer tree (ids, names, kinds, bounds, fill/stroke; `opacity` as a 0–1 fraction and `opacityPct` in the 0–100 % scale the drawing tools take), selection, undo history, current tool and default paint.",
        {
            "additionalProperties": False,
            "properties": {
                "childLimit": {
                    "description": "Children shown per node (default all; a level that shows fewer reports childCount)",
                    "minimum": 0,
                    "type": "integer",
                },
                "depth": {
                    "description": "Child levels of the layer tree to include (default all; 0 = top layers with counts)",
                    "minimum": 0,
                    "type": "integer",
                },
                "ids": {
                    "description": "List just these nodes (any level) as `nodes` instead of the whole layer tree; an unknown id is an error",
                    "items": {"minimum": 0, "type": "integer"},
                    "maxItems": 10000,
                    "type": "array",
                },
                "kind": {
                    "description": "List every node of this panel label (Layer, Group, Path, Type, Image, ...; ignores case) as `nodes`, each with its ancestor `path`; searches the subtrees of `ids` when given",
                    "type": "string",
                },
                "limit": {
                    "description": "At most this many layers or nodes (the reply adds `total`)",
                    "minimum": 0,
                    "type": "integer",
                },
                "offset": {
                    "description": "Layers or nodes skipped first (default 0)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "pathfinder",
        "Combine the selected (or `ids`) objects destructively, back to front: unite, minusFront, intersect, exclude, divide, trim, merge, crop, outline, minusBack.",
        {
            "additionalProperties": False,
            "properties": {
                "ids": {"items": {"type": "integer"}, "type": "array"},
                "operation": {
                    "enum": [
                        "unite",
                        "minusFront",
                        "intersect",
                        "exclude",
                        "divide",
                        "trim",
                        "merge",
                        "crop",
                        "outline",
                        "minusBack",
                    ],
                    "type": "string",
                },
            },
            "required": ["operation"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "render_preview",
        "Render an artboard (default the first) as inline PNG without changing the document.",
        {
            "additionalProperties": False,
            "properties": {
                "artboard": {
                    "description": "0-based artboard (default 0)",
                    "minimum": 0,
                    "type": "integer",
                },
                "max_side": {"maximum": 4096, "minimum": 1, "type": "integer"},
                "traceViews": {
                    "description": "Draw Image Trace objects in the view set with imageTrace.setView (outlines, the source image…), as the app's window does; by default they draw their tracing result, as exports do",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "select_tool",
        "Switch the active tool (as clicking it in the Tools panel).",
        {
            "additionalProperties": False,
            "properties": {"tool": {"description": "Tool id", "type": "string"}},
            "required": ["tool"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "transform",
        "Move, rotate, scale, reflect or shear the selection (or `ids`); several may be combined and run in that order.",
        {
            "additionalProperties": False,
            "properties": {
                "copy": {"type": "boolean"},
                "dx": {"description": "Move right", "type": "number"},
                "dy": {"description": "Move down", "type": "number"},
                "ids": {"items": {"type": "integer"}, "type": "array"},
                "origin": {
                    "items": {"type": "number"},
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array",
                },
                "reflect": {"enum": ["vertical", "horizontal"], "type": "string"},
                "rotate": {"description": "Rotation in degrees", "type": "number"},
                "scale": {"description": "Uniform scale in %", "type": "number"},
                "scaleX": {"description": "Horizontal scale in %", "type": "number"},
                "scaleY": {"description": "Vertical scale in %", "type": "number"},
                "shear": {
                    "description": "Shear angle in degrees (horizontal axis)",
                    "type": "number",
                },
            },
            "type": "object",
        },
        False,
    ),
)
