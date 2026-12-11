"""The declared solidcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "solidcraft",
        "body_topology",
        "The edges (index, midpoint, length, endpoints) and faces (index, name, area, centroid, plane normal, a `point` that lies on the face, and for a cylindrical face its `cylinder`: origin, axis, radius) of a body.",
        {
            "additionalProperties": False,
            "properties": {
                "body": {"description": 'Body name, e.g. "Body1"', "type": "string"},
                "faces": {
                    "description": '"all" (default): every edge and face. "cylinders": only the cylindrical faces, merged, with their extent along the axis, and no edges',
                    "enum": ["all", "cylinders"],
                    "type": "string",
                },
            },
            "required": ["body"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "check_parameters",
        "Try parameter values without keeping them: set every parameter in `set` with one rebuild, report what `report` asks for, and put the design back exactly as it was (undo history included).",
        {
            "additionalProperties": False,
            "properties": {
                "report": {
                    "description": "What to report: measure, cylinders, errors (default all three)",
                    "items": {
                        "enum": ["measure", "cylinders", "errors"],
                        "type": "string",
                    },
                    "type": "array",
                },
                "set": {
                    "additionalProperties": {"type": ["number", "string"]},
                    "description": 'Values to try, by parameter name: a number (mm) or an expression ("140 mm", "wall * 2"), as set_parameter\'s `value`',
                    "type": "object",
                },
            },
            "required": ["set"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "execute",
        "Run one command with JSON parameters, exactly as the toolbar, palette and scripts do.",
        {
            "additionalProperties": False,
            "properties": {
                "command": {
                    "description": "Command id (see list_commands)",
                    "type": "string",
                },
                "expect": {
                    "additionalProperties": False,
                    "description": 'Check the design after the call against the numbers you computed: {volume_mm3?, tol? (relative, default 0.002), bodies?, bbox?: {min: [x,y,z], max: [x,y,z]} (each coordinate within 0.05 mm)}. The reply gains `expectation`: {ok, measured: {volume_mm3, bodies, bbox}, expected, mismatch: ["volume: measured X, expected Y (+Z %)", ...]}. A mismatch is a tool error that names it first; the design is kept as built, so inspect it and fix it or carry on',
                    "properties": {
                        "bbox": {
                            "additionalProperties": False,
                            "description": "Bounding box of all bodies together, mm, each coordinate within 0.05 mm",
                            "properties": {
                                "max": {
                                    "items": {"type": "number"},
                                    "maxItems": 3,
                                    "minItems": 3,
                                    "type": "array",
                                },
                                "min": {
                                    "items": {"type": "number"},
                                    "maxItems": 3,
                                    "minItems": 3,
                                    "type": "array",
                                },
                            },
                            "required": ["min", "max"],
                            "type": "object",
                        },
                        "bodies": {
                            "description": "Number of bodies",
                            "type": "integer",
                        },
                        "tol": {
                            "description": "Relative tolerance on the volume (default 0.002)",
                            "type": "number",
                        },
                        "volume_mm3": {
                            "description": "Total volume of the closed bodies, mm³",
                            "type": "number",
                        },
                    },
                    "type": "object",
                },
                "params": {"description": "The command's parameters", "type": "object"},
                "verbose": {
                    "description": "false: omit the full feature body list and sketch ids repeated outside `created`; keep created_bodies, changed_bodies and removed_bodies (default true)",
                    "type": "boolean",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "export",
        "Export bodies to STEP (.",
        {
            "additionalProperties": False,
            "properties": {
                "bodies": {
                    "description": "Body names (default: all; not with urdf)",
                    "items": {"type": "string"},
                    "type": "array",
                },
                "effort": {
                    "description": "urdf: joint effort limit, N or N m (default 1000)",
                    "type": "number",
                },
                "format": {
                    "enum": ["step", "3mf", "3mf-tagged", "stl", "stla", "obj", "urdf"],
                    "type": "string",
                },
                "mesh_prefix": {
                    "description": "urdf: put before each mesh file name (default: none, so relative to the .urdf)",
                    "type": "string",
                },
                "path": {"description": "Output file", "type": "string"},
                "velocity": {
                    "description": "urdf: joint velocity limit, m/s or rad/s (default 10)",
                    "type": "number",
                },
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "inspect_design",
        "The whole design: user parameters (expression, value, errors), the timeline (features with type, suppressed, rolled back, error, warning, timing), bodies (volume, area, centre of mass, bounding box, face/edge/vertex counts), sketches (curves with ids and coordinates, points, constraints, profiles, degrees of freedom, solve status), assembly joints (what each origin is attached to: occurrence, the feature, face, edge or sketch curve its face names refer to, whether it resolves and why not; `execute` `joint.",
        {
            "additionalProperties": False,
            "properties": {
                "joints": {
                    "description": "Joint definitions as joint.inspect gives them, when the design has joints (default true)",
                    "type": "boolean",
                },
                "measure": {
                    "description": "Measure bodies (default true)",
                    "type": "boolean",
                },
                "sketches": {
                    "description": "Full sketch contents (default true; false = summary only)",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "list_commands",
        "The command catalog: id, label, toolbar tab/panel, shortcut, one-line parameter docs and whether the command is enabled right now.",
        {
            "additionalProperties": False,
            "properties": {
                "filter": {
                    "description": 'Substring to match, e.g. "sketch", "fillet", "pattern"',
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "measure",
        "Volume (mm³), surface area (mm²), centre of mass, bounding box and face/edge/vertex counts of one body or all bodies, with totals.",
        {
            "additionalProperties": False,
            "properties": {
                "body": {
                    "description": "Body name (default: all bodies)",
                    "type": "string",
                },
                "items": {
                    "description": 'One or two selections to measure instead of bodies, e.g. {"type": "face", "body": "Body1", "index": 3, "point": [x,y,z]}',
                    "items": {"type": "object"},
                    "type": "array",
                },
                "names_only": {
                    "description": "Only each body's name (assembly occurrences included) and its definition's, without measuring (default false)",
                    "type": "boolean",
                },
                "summary": {
                    "description": "Per body only name, volume_mm3, bbox {min, max}, faces and closed, and total.volume_mm3 (default false: the full reply)",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "new_design",
        "Start a new, empty design (unsaved changes to the current one are discarded).",
        {
            "additionalProperties": False,
            "properties": {
                "name": {
                    "description": "Design name (default Untitled)",
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "solidcraft",
        "set_parameter",
        "Create or change a user parameter and re-evaluate the timeline.",
        {
            "additionalProperties": False,
            "properties": {
                "comment": {
                    "description": "Comment shown in the parameters table",
                    "type": "string",
                },
                "expression": {
                    "description": "Same as `value` (the parameters.change name); give one of the two",
                    "type": ["number", "string"],
                },
                "name": {"description": "Parameter name", "type": "string"},
                "unit": {
                    "description": 'mm, deg or "" (unitless); default from the expression',
                    "type": "string",
                },
                "value": {
                    "description": "Number or expression (or give it as `expression`)",
                    "type": ["number", "string"],
                },
            },
            "required": ["name"],
            "type": "object",
        },
        False,
    ),
)
