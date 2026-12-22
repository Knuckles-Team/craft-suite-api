"""The declared photocraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "photocraft",
        "command_list",
        "List engine commands.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "enabled_only": {
                    "default": None,
                    "description": "Only commands that can run right now.",
                    "type": ["boolean", "null"],
                },
                "filter": {
                    "default": None,
                    "description": "Only commands whose id, label or keywords contain this text (case-insensitive).",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_export",
        "Export the document to another format (same as doc_save with an explicit path/format).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "ddsCompression": {
                    "default": None,
                    "description": 'DDS: "none" (uncompressed, the default), "bc1" (DXT1: alpha on or off), "bc2" (DXT3) or\n"bc3" (DXT5).',
                    "type": ["string", "null"],
                },
                "ddsMipmaps": {
                    "default": False,
                    "description": "DDS: also write the full mip chain, each level a box filter of the one above.",
                    "type": "boolean",
                },
                "dpxBits": {
                    "default": None,
                    "description": "DPX: 8, 10, 12 or 16 bits per sample. Unset: 8 for an 8-bit document, else 16.",
                    "format": "uint8",
                    "maximum": 255,
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "format": {
                    "default": None,
                    "description": "Format override as an extension (pcraft, psd, png, jpg, tif, webp, exr, …).",
                    "type": ["string", "null"],
                },
                "index": {
                    "default": None,
                    "format": "uint",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "path": {
                    "default": None,
                    "description": "Target beneath the configured automation write root: relative (forward slashes) or absolute.\nThe extension selects the format. Omit to write back to the document's own file, which\nworks only for a PSD, PSB or .pcraft file kept in its own format; any other save needs\n`path`, so a flattened or converted copy never replaces the opened file.",
                    "type": ["string", "null"],
                },
                "quality": {
                    "default": None,
                    "description": "JPEG or WebP quality 1..100. A WebP saved with a quality is lossy; without one it is lossless.",
                    "format": "uint8",
                    "maximum": 255,
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "tgaBits": {
                    "default": None,
                    "description": "TGA: 24 or 32 bits per pixel. 32 writes the alpha channel (or else the transparency) as the\nalpha, 24 none. Unset: 32 with an alpha channel or transparency, else 24.",
                    "format": "uint8",
                    "maximum": 255,
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "tiffLayers": {
                    "default": False,
                    "description": "TIFF: keep the layers (Photoshop layer data). Off by default: a flat TIFF.",
                    "type": "boolean",
                },
                "pcraftFullComposite": {
                    "default": None,
                    "description": ".pcraft: request the flattened document at its canvas size as `composite/full.png`.\nThe save may omit it; check the manifest's `full_composite` member. Off by default.",
                    "type": ["boolean", "null"],
                },
                "tiffCompression": {
                    "default": None,
                    "description": 'TIFF: image compression, "none" (the default), "lzw" or "zip".',
                    "type": ["string", "null"],
                },
                "tiffPyramid": {
                    "default": False,
                    "description": "TIFF: Save Image Pyramid, half-size copies after the full image.",
                    "type": "boolean",
                },
                "tiffTransparency": {
                    "default": None,
                    "description": "TIFF: Save Transparency. On keeps the transparency, ahead of any alpha or spot channels;\noff composites the image over white. Unset: kept unless the document has alpha or spot\nchannels.",
                    "type": ["boolean", "null"],
                },
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "photocraft",
        "doc_export_layers",
        "Export top-level layers as files (groups merged).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "dir": {
                    "description": "Directory beneath the configured automation write root: relative (forward slashes) or absolute.",
                    "type": "string",
                },
                "format": {
                    "default": None,
                    "description": "Export format (default png).",
                    "type": ["string", "null"],
                },
                "index": {
                    "default": None,
                    "description": "Document index from `session_list` (default: the active document).",
                    "format": "uint",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "prefix": {
                    "default": None,
                    "description": "Filename prefix (default: the document name).",
                    "type": ["string", "null"],
                },
                "quality": {
                    "default": None,
                    "description": "Encoder quality, 0..12, for the formats that take one.",
                    "format": "double",
                    "type": ["number", "null"],
                },
                "visible_only": {
                    "default": None,
                    "description": "Export only the layers that are visible (default true).",
                    "type": ["boolean", "null"],
                },
            },
            "required": ["dir"],
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "photocraft",
        "doc_inspect",
        "Document state as JSON: layer tree (top to bottom), history, selection, active layer.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "index": {
                    "default": None,
                    "description": "Document index from `session_list` (default: the active document).",
                    "format": "uint",
                    "minimum": 0,
                    "type": ["integer", "null"],
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_open",
        "Open an image or document file and make it active.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "path": {
                    "description": "Path beneath the configured automation read root: relative (forward slashes) or absolute.",
                    "type": "string",
                },
                "approve_high_memory": {
                    "default": False,
                    "description": "Explicitly approve high-memory PSD/PSB imports that fit within the hard memory budget.",
                    "type": "boolean",
                },
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_select",
        "Make the document at `index` active.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "index": {"format": "uint", "minimum": 0, "type": "integer"}
            },
            "required": ["index"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "session_list",
        "List open documents (index, name, size, dirty) and the active index.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
)
