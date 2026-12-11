"""The declared texturecraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "texturecraft",
        "bake",
        "Bake mesh maps (ambient occlusion, curvature, thickness, …) for generators and smart materials.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "cpu": {
                    "description": "Cast the rays on the CPU even when a GPU is available.",
                    "type": ["boolean", "null"],
                },
                "maps": {
                    "description": 'Mesh map ids, e.g. ["ambientOcclusion", "curvature"] (default: the set\'s bake settings).',
                    "items": {"type": "string"},
                    "type": ["array", "null"],
                },
                "resolution": {
                    "description": "Bake resolution (power of two).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "ts": {
                    "description": 'Texture set index or "all" (default: the active one).'
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "texturecraft",
        "command_batch",
        "Run several commands in order: steps [{id, params}].",
        {
            "$defs": {
                "RunParams": {
                    "properties": {
                        "id": {
                            "description": "Command id from `command_list`, e.g. `layer.add.fill`, `mask.add.black`, `edit.undo`.",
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
        "texturecraft",
        "command_list",
        "List engine commands: id, label, menu path, shortcut, params doc and whether it can run now.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "filter": {
                    "description": "Only commands whose id or label contains this text (case-insensitive).",
                    "type": ["string", "null"],
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "texturecraft",
        "command_run",
        "Run an engine command by id with JSON params (see command_list).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "id": {
                    "description": "Command id from `command_list`, e.g. `layer.add.fill`, `mask.add.black`, `edit.undo`.",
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
        "texturecraft",
        "mesh_import",
        "New project from a mesh file (path relative to the read root): one texture set per material.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "path": {
                    "description": "Mesh file relative to the read root: .glb, .gltf (with its .bin files and images beside it), .fbx, .dae, .usd, .usda, .usdc,\n.usdz, .abc, .obj, .ply, .stl.",
                    "type": "string",
                },
                "resolution": {
                    "description": "Texture set resolution (default 2048).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "texturecraft",
        "project_new",
        "Start a new project on a built-in mesh (one texture set per material, each with an empty paint layer).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "mesh": {
                    "description": "Built-in mesh: material_ball (default), sphere, cube, rounded_cube, cylinder, torus, plane, crate.",
                    "type": ["string", "null"],
                },
                "name": {"type": ["string", "null"]},
                "resolution": {
                    "description": "Texture set resolution, a power of two from 128 to 8192 (default 1024).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "template": {
                    "description": 'Project template (channels, normal format, resolution, shader): a name from the\n`project.templates` command, e.g. "PBR - Metallic Roughness" (default) or "PBR - Specular Glossiness".',
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "texturecraft",
        "project_open",
        "Open a .",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "path": {
                    "description": "Forward-slash path relative to the read root.",
                    "type": "string",
                }
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "texturecraft",
        "textures_export",
        "Export textures with a preset into a folder relative to the write root.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "dir": {
                    "description": "Output folder relative to the write root (created if missing; `.` = the root).",
                    "type": "string",
                },
                "format": {
                    "description": "File format override: png, jpg, tga, tif, exr, …",
                    "type": ["string", "null"],
                },
                "padding": {
                    "description": "none | dilation | dilationDefault | infinite",
                    "type": ["string", "null"],
                },
                "preset": {
                    "description": 'Preset name from `command_run export.presets`, e.g. "glTF PBR Metal Roughness".',
                    "type": ["string", "null"],
                },
                "size": {
                    "description": "Output size in pixels (power of two).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "ts": {"description": 'Texture set index or "all" (default all).'},
            },
            "required": ["dir"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "texturecraft",
        "viewport_render",
        "Headless: render the 3D view (or the 2D UV view) as a PNG image, up to 2048 px a side.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "bounces": {
                    "description": "Light bounces when path tracing (default 6).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "cpu": {
                    "description": "Path trace on the CPU even when a GPU is available.",
                    "type": ["boolean", "null"],
                },
                "height": {
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "pitch": {
                    "description": "Camera pitch in degrees (-89..89) for this render only.",
                    "format": "float",
                    "type": ["number", "null"],
                },
                "samples": {
                    "description": "Path trace the 3D view with this many samples per pixel (1..4096) instead of the\nreal-time viewport: slower, physically based light transport; on the GPU when it has\ncompute shaders, otherwise on the CPU (no GPU needed).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "view": {
                    "description": "`3d` (default) or `2d` (the UV view of the active texture set).",
                    "type": ["string", "null"],
                },
                "width": {
                    "description": "Pixels, 16..2048 (default: the session viewport, the space `paint_stroke` points use).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "yaw": {
                    "description": "Camera yaw in degrees for this render only.",
                    "format": "float",
                    "type": ["number", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
)
