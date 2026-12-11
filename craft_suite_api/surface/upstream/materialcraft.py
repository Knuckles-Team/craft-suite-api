"""The declared materialcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "materialcraft",
        "command_batch",
        "Run several commands in order: steps [{id, params}].",
        {
            "$defs": {
                "RunParams": {
                    "properties": {
                        "id": {
                            "description": "Command id from `command_list`, e.g. `graph.node.add`, `graph.connect`, `edit.undo`.",
                            "type": "string",
                        },
                        "params": {
                            "description": "Command parameters (see the command's `params` doc). Omitted = defaults; never a dialog."
                        },
                    },
                    "required": ["id"],
                    "type": "object",
                }
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "steps": {
                    "description": "Commands run in order; the batch stops at the first error and reports its index.",
                    "items": {"$ref": "#/$defs/RunParams"},
                    "type": "array",
                }
            },
            "required": ["steps"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "command_list",
        "List engine commands: id, label, menu path, shortcut, params doc and whether it can run now.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "filter": {
                    "description": "Only entries whose id or label contains this text (case-insensitive).",
                    "type": ["string", "null"],
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "command_run",
        "Run an engine command by id with JSON params (see command_list).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "id": {
                    "description": "Command id from `command_list`, e.g. `graph.node.add`, `graph.connect`, `edit.undo`.",
                    "type": "string",
                },
                "params": {
                    "description": "Command parameters (see the command's `params` doc). Omitted = defaults; never a dialog."
                },
            },
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "graph_new",
        "Add a new graph to the package from a template and open it.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "name": {"type": ["string", "null"]},
                "size": {
                    "description": "Graph size in pixels, a power of two from 16 to 8192 (default 1024).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "template": {
                    "description": "Template id: empty, pbr (default: six material outputs), bricks, stone_tiles, wood, metal_plates, rusty_metal, lava, marble, wicker, fabric, ground.",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "library_list",
        "The node library: every node's id, label, category, input and output ports and parameters (id, default, range, enum options).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "category": {
                    "description": 'Only nodes in this library category, e.g. "Noises", "Patterns", "Filters/Blurs".',
                    "type": ["string", "null"],
                },
                "filter": {
                    "description": "Only nodes whose id or label contains this text.",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "node_add",
        "Add a node to the open graph (optionally wired from another node's output).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "at": {
                    "description": "Graph position `[x, y]` (default: right of `connectFrom`, else the origin).",
                    "items": {"format": "float", "type": "number"},
                    "maxItems": 2,
                    "minItems": 2,
                    "type": ["array", "null"],
                },
                "connectFrom": {
                    "description": "Wire `{node, port?}`'s output into the new node's first input."
                },
                "def": {
                    "description": "Node definition id from `library_list`, e.g. `perlin_noise`, `blend`, `levels`, `normal`, `output`.",
                    "type": "string",
                },
                "params": {
                    "description": 'Parameter values by id (see `library_list`): numbers, `[x, y]`, `"#rrggbb"`, enum indices.'
                },
            },
            "required": ["def"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "outputs_export",
        "Cook a graph at full size and write every output (base color, normal, roughness, …) into a folder relative to the write root.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "depth": {
                    "description": "8, 16 or 32 bits (default: the graph's output format).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "dir": {
                    "description": "Output folder relative to the write root (created if missing; `.` = the root).",
                    "type": "string",
                },
                "format": {
                    "description": "png (default), jpg, tga, tif, bmp, webp, exr, hdr.",
                    "type": ["string", "null"],
                },
                "graph": {
                    "description": "Graph index (default: the open graph).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "pattern": {
                    "description": "File name pattern with $(graph), $(identifier) and $(usage) (default `$(graph)_$(identifier)`).",
                    "type": ["string", "null"],
                },
            },
            "required": ["dir"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "package_open",
        "Open an .",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "path": {
                    "description": "Forward-slash path relative to the workspace root.",
                    "type": "string",
                }
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "view_render",
        "Headless: render the material on the 3D view's scene, or a node's output (view 2d), as a PNG up to 2048 px a side.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "displacement": {
                    "description": "With `hq`: displacement depth in scene radii (default 0.04).",
                    "format": "float",
                    "type": ["number", "null"],
                },
                "full": {
                    "description": "Cook at the full graph size instead of the preview size.",
                    "type": ["boolean", "null"],
                },
                "height": {
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "hq": {
                    "description": "3D beauty render: real displacement from the height output, ambient occlusion and a\nshadowed key light (slower).",
                    "type": ["boolean", "null"],
                },
                "node": {
                    "description": "2D: the node to show (default: the 2D view's node, else the first output).",
                    "format": "uint64",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "pitch": {"format": "float", "type": ["number", "null"]},
                "port": {
                    "description": "2D: the output port index.",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "scene": {
                    "description": "3D scene: rounded_cube, cube, sphere, cylinder, plane, torus, material_ball.",
                    "type": ["string", "null"],
                },
                "tiling": {
                    "description": "3D: UV repeats of the material on the scene for this render only.",
                    "format": "float",
                    "type": ["number", "null"],
                },
                "view": {
                    "description": "`3d` (default: the material on the 3D view's scene) or `2d` (a node's output).",
                    "type": ["string", "null"],
                },
                "width": {
                    "description": "Pixels, 16..2048.",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "yaw": {
                    "description": "Camera yaw/pitch in degrees for this render only.",
                    "format": "float",
                    "type": ["number", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
)
