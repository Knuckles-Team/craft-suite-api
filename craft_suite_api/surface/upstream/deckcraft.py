"""The declared deckcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "deckcraft",
        "add_shape",
        "Insert a preset shape (rect, roundRect, ellipse, triangle, diamond, rightArrow, chevron, star5, heart, cloud, wedgeRectCallout, line, straightConnector1… see shape.",
        {
            "additionalProperties": False,
            "properties": {
                "fill": {"description": "Fill colour", "type": "string"},
                "h": {"description": "Height (pt)", "type": "number"},
                "line": {"description": "Outline colour or `none`", "type": "string"},
                "preset": {"description": "Preset name", "type": "string"},
                "text": {"description": "Text inside", "type": "string"},
                "w": {"description": "Width (pt)", "type": "number"},
                "x": {"description": "Left (pt)", "type": "number"},
                "y": {"description": "Top (pt)", "type": "number"},
            },
            "required": ["preset", "x", "y", "w", "h"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "add_slide",
        "Insert a slide after the current one with a layout (title, titleAndContent, sectionHeader, twoContent, comparison, titleOnly, blank, contentWithCaption, pictureWithCaption) and optional title/body text (body: one paragraph per line, leading tabs indent).",
        {
            "additionalProperties": False,
            "properties": {
                "body": {"description": "Body text", "type": "string"},
                "layout": {"description": "Layout name or kind", "type": "string"},
                "title": {"description": "Title text", "type": "string"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "add_text_box",
        "Insert a text box.",
        {
            "additionalProperties": False,
            "properties": {
                "align": {"description": "left|center|right|justify", "type": "string"},
                "color": {"description": "Text colour", "type": "string"},
                "h": {"description": "Height (pt)", "type": "number"},
                "size": {"description": "Font size (pt)", "type": "number"},
                "text": {
                    "description": "Text (one paragraph per line)",
                    "type": "string",
                },
                "w": {"description": "Width (pt)", "type": "number"},
                "x": {"description": "Left (pt)", "type": "number"},
                "y": {"description": "Top (pt)", "type": "number"},
            },
            "required": ["x", "y", "w", "text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "export",
        "Export slides: png/jpeg (one slide, or all with all:true), pptx, deckcraft, outline text, pdf (slides, notes pages or handouts), or an animated gif of the deck (one frame per slide).",
        {
            "additionalProperties": False,
            "properties": {
                "all": {"description": "All slides (images)", "type": "boolean"},
                "dpi": {
                    "description": "PDF: raster resolution of slide artwork, 36-600 (default 200)",
                    "type": "number",
                },
                "format": {
                    "description": "Output format (default: from the path's extension)",
                    "enum": [
                        "png",
                        "jpeg",
                        "pptx",
                        "deckcraft",
                        "outline",
                        "rtf",
                        "pdf",
                        "gif",
                    ],
                    "type": "string",
                },
                "frame": {
                    "description": "PDF notes/handouts: thin frame around each slide (default true)",
                    "type": "boolean",
                },
                "includeHidden": {
                    "description": "PDF and GIF: include hidden slides (default false)",
                    "type": "boolean",
                },
                "layout": {
                    "description": "PDF page layout (default slides)",
                    "enum": ["slides", "notes", "handouts"],
                    "type": "string",
                },
                "loop": {
                    "description": "GIF: loop forever (true, default) or play once (false)",
                    "type": "boolean",
                },
                "orientation": {
                    "description": "PDF notes/handouts: page orientation (default portrait)",
                    "enum": ["portrait", "landscape"],
                    "type": "string",
                },
                "paper": {
                    "description": "PDF notes/handouts: paper size (default letter)",
                    "enum": ["letter", "a4", "legal", "a3"],
                    "type": "string",
                },
                "path": {"description": "Output path", "type": "string"},
                "perPage": {
                    "description": "PDF handouts: slides per page (default 6)",
                    "enum": [1, 2, 3, 4, 6, 9],
                    "type": "integer",
                },
                "scale": {
                    "description": "Pixels per point for images (default 2)",
                    "type": "number",
                },
                "secondsPerSlide": {
                    "description": "GIF: seconds each slide shows (default 5)",
                    "maximum": 600,
                    "minimum": 0.1,
                    "type": "number",
                },
                "slide": {
                    "description": "Slide index for images",
                    "minimum": 0,
                    "type": "integer",
                },
                "slides": {
                    "description": "PDF and GIF: slide indices to export, in order (default all)",
                    "items": {"minimum": 0, "type": "integer"},
                    "type": "array",
                },
                "textLayer": {
                    "description": "PDF: invisible text layer for search, select and copy (default true)",
                    "type": "boolean",
                },
                "width": {
                    "description": "GIF: frame width in pixels, or a size: small 640, medium 960 (default), large 1280, extraLarge 1920; the height follows the slide's shape",
                    "oneOf": [
                        {"maximum": 3840, "minimum": 16, "type": "integer"},
                        {
                            "enum": ["small", "medium", "large", "extraLarge"],
                            "type": "string",
                        },
                    ],
                },
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "insert_chart",
        "Insert a chart (column, bar, line, pie, doughnut, area, scatter, stackedColumn…) with categories and series, optionally at a box.",
        {
            "additionalProperties": False,
            "properties": {
                "categories": {"items": {"type": "string"}, "type": "array"},
                "h": {"description": "Height", "type": "number"},
                "series": {
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "name": {"description": "Series name", "type": "string"},
                            "values": {"items": {"type": "number"}, "type": "array"},
                        },
                        "required": ["values"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "title": {"description": "Chart title", "type": "string"},
                "type": {"description": "Chart type", "type": "string"},
                "w": {"description": "Width", "type": "number"},
                "x": {"description": "Left", "type": "number"},
                "y": {"description": "Top", "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "inspect_document",
        "Slides (index, id, title, layout, shape count, transition, animations, notes), sections, theme, layouts, media and the selection.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "new_presentation",
        "Start a new presentation (one title slide).",
        {
            "additionalProperties": False,
            "properties": {
                "blank": {"description": "No first slide", "type": "boolean"},
                "theme": {"description": "Theme name", "type": "string"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "render_slide",
        "Render a slide to a PNG image and return it, to check your work visually.",
        {
            "additionalProperties": False,
            "properties": {
                "edit": {
                    "description": "Show placeholder prompts like the editor",
                    "type": "boolean",
                },
                "scale": {
                    "description": "Pixels per point (default 1 = 960×540 for 16:9)",
                    "type": "number",
                },
                "slide": {
                    "description": "Slide index (default: current)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "save_presentation",
        "Save the active presentation (.",
        {
            "additionalProperties": False,
            "properties": {
                "path": {
                    "description": "File path (optional when it was opened from a file)",
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
)
