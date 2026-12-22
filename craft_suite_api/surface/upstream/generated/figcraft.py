"""The generated figcraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "figcraft",
        "cmd_file_new",
        "figcraft: New design file [File] (Cmd+N) (command `file.new`). Params: {name?}",
        {
            "additionalProperties": True,
            "properties": {
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) o",
                },
                "name": {},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "cmd_image_place",
        "figcraft: Place image (command `image.place`). Params: {data (base64) | path, x?, y?, width?, height?, parent?, name? (default Image), target? (an existing layer: the image is added on top of its fills instead of making a layer), mode? (fill|fit|crop|tile)} → {id, image, width, height, imageProfile (its embedded colour profile; null: taken as sRGB)}",
        {
            "additionalProperties": True,
            "properties": {
                "data": {},
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) o",
                },
                "height": {},
                "mode": {},
                "name": {},
                "parent": {},
                "target": {},
                "width": {},
                "x": {},
                "y": {},
            },
            "type": "object",
        },
        False,
    ),
)
