"""The declared vectorcraft upstream tools, in served order (part 1)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "vectorcraft",
        "draw_path",
        "Create a path from points ([[x,y],…] or [{x,y,in?",
        {
            "additionalProperties": False,
            "properties": {
                "cap": {
                    "description": "Stroke cap",
                    "enum": ["butt", "round", "square", "projecting"],
                    "type": "string",
                },
                "closed": {
                    "description": "Close the path (points only)",
                    "type": "boolean",
                },
                "d": {
                    "description": 'SVG path data (alternative to points), e.g. "M0 0 L100 0 L50 80 Z"',
                    "type": "string",
                },
                "dash": {
                    "anyOf": [
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "description": "Dash and gap lengths in pt ([d, g, …]), or null for a solid stroke (stroke.set `dash`)",
                },
                "effects": {
                    "description": "Live effects applied in order, as apply_effect: [{effect: id (effect.list), params?: {…}}]",
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "effect": {
                                "description": 'Effect id, e.g. "blur.gaussian"',
                                "type": "string",
                            },
                            "params": {"type": "object"},
                        },
                        "required": ["effect"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "fill": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Fill: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "join": {
                    "description": "Stroke corner join",
                    "enum": ["miter", "round", "bevel"],
                    "type": "string",
                },
                "name": {"description": "Name in the Layers panel", "type": "string"},
                "opacity": {
                    "description": "Opacity in % (object.setProps `opacity`); doc_inspect reads it back as `opacityPct` (its `opacity` is a 0–1 fraction)",
                    "maximum": 100,
                    "minimum": 0,
                    "type": "number",
                },
                "points": {
                    "description": "Anchors: [x,y] pairs or {x, y, in?, out?, smooth?} objects",
                    "items": {
                        "anyOf": [
                            {
                                "items": {"type": "number"},
                                "minItems": 2,
                                "type": "array",
                            },
                            {"type": "object"},
                        ]
                    },
                    "type": "array",
                },
                "stroke": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Stroke: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "strokeWidth": {"description": "Stroke weight in pt", "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "draw_shape",
        "Create a live shape and apply optional paint.",
        {
            "additionalProperties": False,
            "properties": {
                "cap": {
                    "description": "Stroke cap",
                    "enum": ["butt", "round", "square", "projecting"],
                    "type": "string",
                },
                "cx": {"description": "Centre x (polygon/star)", "type": "number"},
                "cy": {"description": "Centre y (polygon/star)", "type": "number"},
                "dash": {
                    "anyOf": [
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "description": "Dash and gap lengths in pt ([d, g, …]), or null for a solid stroke (stroke.set `dash`)",
                },
                "effects": {
                    "description": "Live effects applied in order, as apply_effect: [{effect: id (effect.list), params?: {…}}]",
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "effect": {
                                "description": 'Effect id, e.g. "blur.gaussian"',
                                "type": "string",
                            },
                            "params": {"type": "object"},
                        },
                        "required": ["effect"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "fill": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Fill: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "height": {
                    "description": "Height (rectangle/ellipse)",
                    "type": "number",
                },
                "join": {
                    "description": "Stroke corner join",
                    "enum": ["miter", "round", "bevel"],
                    "type": "string",
                },
                "name": {"description": "Name in the Layers panel", "type": "string"},
                "opacity": {
                    "description": "Opacity in % (object.setProps `opacity`); doc_inspect reads it back as `opacityPct` (its `opacity` is a 0–1 fraction)",
                    "maximum": 100,
                    "minimum": 0,
                    "type": "number",
                },
                "points": {
                    "description": "Star points (default 5)",
                    "minimum": 3,
                    "type": "integer",
                },
                "radius": {
                    "description": "Corner radius (rectangle) or radius (polygon)",
                    "type": "number",
                },
                "radius1": {"description": "Star outer radius", "type": "number"},
                "radius2": {"description": "Star inner radius", "type": "number"},
                "rotation": {
                    "description": "Rotation in degrees (polygon/star)",
                    "type": "number",
                },
                "shape": {
                    "enum": ["rectangle", "ellipse", "polygon", "star", "line"],
                    "type": "string",
                },
                "sides": {
                    "description": "Polygon sides (default 6)",
                    "minimum": 3,
                    "type": "integer",
                },
                "stroke": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Stroke: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "strokeWidth": {"description": "Stroke weight in pt", "type": "number"},
                "width": {"description": "Width (rectangle/ellipse)", "type": "number"},
                "x": {"description": "Left (rectangle/ellipse)", "type": "number"},
                "x1": {"description": "Line start x", "type": "number"},
                "x2": {"description": "Line end x", "type": "number"},
                "y": {"description": "Top (rectangle/ellipse)", "type": "number"},
                "y1": {"description": "Line start y", "type": "number"},
                "y2": {"description": "Line end y", "type": "number"},
            },
            "required": ["shape"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "export",
        "Export the active document with the engine's document.",
        {
            "additionalProperties": False,
            "properties": {
                "artboard": {
                    "description": "0-based artboard (default: the first; PDF and .ai default: all)",
                    "minimum": 0,
                    "type": "integer",
                },
                "format": {
                    "description": "Default: from the path's extension",
                    "enum": [
                        "vectorcraft",
                        "svg",
                        "svgz",
                        "pdf",
                        "ai",
                        "png",
                        "jpg",
                        "gif",
                        "webp",
                        "tiff",
                        "bmp",
                        "template",
                        "png8",
                        "txt",
                        "dxf",
                        "eps",
                        "emf",
                        "wmf",
                        "tga",
                        "psd",
                    ],
                    "type": "string",
                },
                "options": {
                    "description": 'More format options, passed through (see run_command document.formats), e.g. {"quality": 80} for jpg or {"advanced": {"outlineText": true}} for PDF text as outlines (default false: live text)',
                    "type": "object",
                },
                "outlineText": {
                    "description": "SVG/SVGZ: true writes text as outlines (viewable without the fonts). DXF takes it too (type outlined anyway unless preserve: editability). PDF uses options.advanced.outlineText instead (default false: live text)",
                    "type": "boolean",
                },
                "path": {
                    "description": "Destination file (omit to get dataBase64)",
                    "type": "string",
                },
                "range": {
                    "description": '1-based artboards such as "1-3, 5" (PDF and .ai: one page each; SVG and SVGZ: one file each; EPS: one file each, after a central file of the whole document when there are two or more and art shows; rasters, DXF, EMF and WMF: one, or one file each with options.useArtboards: true)',
                    "type": "string",
                },
                "scale": {
                    "description": "Raster pixels per point (default 1)",
                    "type": "number",
                },
                "selection": {
                    "description": "Export only the selection, cropped to it",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
)
