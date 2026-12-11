"""The declared effectcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "effectcraft",
        "add_effect",
        "Apply an effect to a layer and optionally set its parameters in one undoable call.",
        {
            "additionalProperties": False,
            "properties": {
                "comp": {
                    "description": "Composition item id or name; omit for the active comp.",
                    "type": ["integer", "string"],
                },
                "effect": {
                    "description": "Effect id or name, e.g. `Gaussian Blur`, `Glow`, `Curves`, `ec.color.levels`.",
                    "type": "string",
                },
                "layer": {
                    "description": 'Layer id (from get_comp), "#n" (1-based index from the top) or layer name.',
                    "type": ["integer", "string"],
                },
                "values": {
                    "additionalProperties": True,
                    "description": 'Parameter id -> value (ids are in the returned `params` paths), e.g. {"blurriness": 12}.',
                    "type": "object",
                },
            },
            "required": ["layer", "effect"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "add_keyframe",
        "Add keyframes to a property (turns the stopwatch on): one with `time` (+ optional `value`, default the current value) or many with `keys: [{time, value}]`, then optionally set their `interpolation`: linear, bezier, hold, easyEase, easyEaseIn, easyEaseOut.",
        {
            "additionalProperties": False,
            "properties": {
                "comp": {
                    "description": "Composition item id or name; omit for the active comp.",
                    "type": ["integer", "string"],
                },
                "interpolation": {
                    "enum": [
                        "linear",
                        "bezier",
                        "hold",
                        "easyEase",
                        "easyEaseIn",
                        "easyEaseOut",
                    ],
                    "type": "string",
                },
                "keys": {
                    "description": "Several keys at once.",
                    "items": {
                        "properties": {
                            "time": {"type": "number"},
                            "value": {
                                "description": 'Number for 1-D properties (50), array for vectors ([960,540]), "#rrggbb" or [r,g,b,a] (0-1) for colours, bool for checkboxes, string for text/menus.'
                            },
                        },
                        "required": ["time"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "layer": {
                    "description": 'Layer id (from get_comp), "#n" (1-based index from the top) or layer name.',
                    "type": ["integer", "string"],
                },
                "path": {
                    "description": "Property path from get_layer: match ids joined by `/`, `#n` for the nth child, or `@uid`. E.g. `transform/position`, `transform/opacity`, `transform/scale`, `transform/rotation`, `effects/#1/blurriness`, `masks/#1/feather`, `@57`.",
                    "type": "string",
                },
                "time": {
                    "description": "Key time in seconds (layer time).",
                    "type": "number",
                },
                "timeBase": {
                    "description": "What `time` counts: layer time (the default) or comp time, as the Timeline shows it.",
                    "enum": ["layer", "comp"],
                    "type": "string",
                },
                "value": {
                    "description": 'Number for 1-D properties (50), array for vectors ([960,540]), "#rrggbb" or [r,g,b,a] (0-1) for colours, bool for checkboxes, string for text/menus.'
                },
            },
            "required": ["layer", "path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "execute_command",
        "Run any engine command by id with JSON params; edits are undoable.",
        {
            "additionalProperties": False,
            "properties": {
                "command": {
                    "description": "Command id, e.g. `comp.new`, `layer.newText`, `effect.apply` (see list_commands).",
                    "type": "string",
                },
                "id": {"description": "Alias of `command`.", "type": "string"},
                "params": {
                    "additionalProperties": True,
                    "description": "Command parameters as documented by list_commands.",
                    "type": "object",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "get_comp",
        "A composition: id, name, size, frame rate, duration, work area, background and its layers top to bottom (id, index, name, type, in/out/start seconds, blend mode, parent, track matte, switches).",
        {
            "additionalProperties": False,
            "properties": {
                "comp": {
                    "description": "Composition item id or name; omit for the active comp.",
                    "type": ["integer", "string"],
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "get_layer",
        "A layer's property tree (transform, masks, effects, text, shape contents, .",
        {
            "additionalProperties": False,
            "properties": {
                "comp": {
                    "description": "Composition item id or name; omit for the active comp.",
                    "type": ["integer", "string"],
                },
                "depth": {
                    "description": "Group depth to expand (default all).",
                    "type": "integer",
                },
                "flat": {
                    "description": "Return a flat list of properties instead of the tree.",
                    "type": "boolean",
                },
                "layer": {
                    "description": 'Layer id (from get_comp), "#n" (1-based index from the top) or layer name.',
                    "type": ["integer", "string"],
                },
                "time": {
                    "description": "Comp time in seconds for values (default: current time).",
                    "type": "number",
                },
            },
            "required": ["layer"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "get_property",
        "Read one property: type, value at `time` (comp seconds; default the current time), whether it is animated, its keyframes (time, value, in/out interpolation) and expression.",
        {
            "additionalProperties": False,
            "properties": {
                "comp": {
                    "description": "Composition item id or name; omit for the active comp.",
                    "type": ["integer", "string"],
                },
                "layer": {
                    "description": 'Layer id (from get_comp), "#n" (1-based index from the top) or layer name.',
                    "type": ["integer", "string"],
                },
                "path": {
                    "description": "Property path from get_layer: match ids joined by `/`, `#n` for the nth child, or `@uid`. E.g. `transform/position`, `transform/opacity`, `transform/scale`, `transform/rotation`, `effects/#1/blurriness`, `masks/#1/feather`, `@57`.",
                    "type": "string",
                },
                "time": {"description": "Comp time in seconds.", "type": "number"},
            },
            "required": ["layer", "path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "list_commands",
        "List engine commands: id, label, menu path, shortcut, `params` doc (e.",
        {
            "additionalProperties": False,
            "properties": {
                "compact": {
                    "description": "Return only each command's `id` and `label` (overrides `schemas`).",
                    "type": "boolean",
                },
                "enabled_only": {
                    "description": "Only commands that can run right now.",
                    "type": "boolean",
                },
                "filter": {
                    "description": "Only commands whose id or label contains this text (case-insensitive).",
                    "type": "string",
                },
                "schemas": {
                    "description": "Also return each command's parameter JSON Schema (`schema`).",
                    "type": "boolean",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "open_project",
        "Open a project: `path` to an .",
        {
            "additionalProperties": False,
            "properties": {
                "demo": {"type": "boolean"},
                "new": {"type": "boolean"},
                "path": {"description": "Path of an .ecproj file.", "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "effectcraft",
        "run_script",
        "Run JavaScript with an After Effects-style scripting object model (app, app.",
        {
            "additionalProperties": False,
            "properties": {
                "code": {
                    "description": 'JavaScript source, e.g. `var c = app.project.items.addComp("Main", 1920, 1080, 1, 5, 30); c.layers.addText("Hi"); c.numLayers`.',
                    "type": "string",
                },
                "name": {
                    "description": "Script name used in error messages (default `script`).",
                    "type": "string",
                },
            },
            "required": ["code"],
            "type": "object",
        },
        False,
    ),
)
