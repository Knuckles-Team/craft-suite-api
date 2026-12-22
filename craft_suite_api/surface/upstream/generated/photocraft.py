"""The generated photocraft command tools (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "photocraft",
        "cmd_image_adjustments_exposure",
        'photocraft: Exposure… (command `image.adjustments.exposure`). Params: {"exposure":-20..20=0,"offset":-0.5..0.5=0,"gamma":0.01..9.99=1} Menu: Image > Adjustments. Needs an open document.',
        {
            "additionalProperties": True,
            "properties": {
                "exposure": {
                    "default": 0,
                    "maximum": 20,
                    "minimum": -20,
                    "type": "number",
                },
                "gamma": {
                    "default": 1,
                    "maximum": 9.99,
                    "minimum": 0.01,
                    "type": "number",
                },
                "offset": {
                    "default": 0,
                    "maximum": 0.5,
                    "minimum": -0.5,
                    "type": "number",
                },
                "wait": {
                    "description": "Wait for a long command (filters, Content-Aware Fill, Photomerge, …) to finish (default\ntrue). With false it runs as a b",
                    "type": ["boolean", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "cmd_image_adjustments_hueSaturation",
        'photocraft: Hue/Saturation… (command `image.adjustments.hueSaturation`). Params: {"hue":-180..180=0,"saturation":-100..100=0,"lightness":-100..100=0,"colorize":bool=false,"reds":json,"yellows":json,"greens":json,"cyans":json,"blues":json,"magentas":json} (per range {"hue","saturation","lightness","range":[4 hue degrees]}; colorize: hue 0..360, saturation 0..100) Menu: Image > Adjustments. Needs an open document.',
        {
            "additionalProperties": True,
            "properties": {
                "blues": {},
                "colorize": {"default": False, "type": "boolean"},
                "cyans": {},
                "greens": {},
                "hue": {
                    "default": 0,
                    "maximum": 180,
                    "minimum": -180,
                    "type": "number",
                },
                "lightness": {
                    "default": 0,
                    "maximum": 100,
                    "minimum": -100,
                    "type": "number",
                },
                "magentas": {},
                "reds": {},
                "saturation": {
                    "default": 0,
                    "maximum": 100,
                    "minimum": -100,
                    "type": "number",
                },
                "wait": {
                    "description": "Wait for a long command (filters, Content-Aware Fill, Photomerge, …) to finish (default\ntrue). With false it runs as a b",
                    "type": ["boolean", "null"],
                },
                "yellows": {},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "cmd_image_crop",
        'photocraft: Crop (command `image.crop`). Params: {"x":px,"y":px,"width":px,"height":px,"angle":-3600..3600=0,"deleteCroppedPixels":bool=true,"contentAware":bool=false,"targetWidth":px,"targetHeight":px,"resolution":ppi,"resample":"bicubic|bilinear|nearest|lanczos|preserveDetails"="bicubic"} → {x,y,width,height,documentWidth,documentHeight,resolution} (targetWidth/targetHeight, both or neither: the cropped area is resampled to exactly that size, as Image Size, in the same undo step; resolution: the document\'s new ppi; deleteCroppedPixels false: the pixels past the frame are kept and, unless contentAware, the Background becomes a normal layer, "Layer 0", so an extension is transparent on every layer (with contentAware the Background stays); contentAware: the Crop tool\'s Fill › Content-Aware Fill, the area a rotated or extending crop uncovers filled from its surroundings on the Background, else the active pixel layer) Menu: Image. Needs an open document.',
        {
            "additionalProperties": True,
            "properties": {
                "angle": {
                    "default": 0,
                    "maximum": 3600,
                    "minimum": -3600,
                    "type": "number",
                },
                "contentAware": {"default": False, "type": "boolean"},
                "deleteCroppedPixels": {"default": True, "type": "boolean"},
                "height": {"type": "number"},
                "resample": {
                    "default": "bicubic",
                    "enum": [
                        "bicubic",
                        "bilinear",
                        "nearest",
                        "lanczos",
                        "preserveDetails",
                    ],
                    "type": "string",
                },
                "resolution": {"type": "number"},
                "targetHeight": {"type": "number"},
                "targetWidth": {"type": "number"},
                "wait": {
                    "description": "Wait for a long command (filters, Content-Aware Fill, Photomerge, …) to finish (default\ntrue). With false it runs as a b",
                    "type": ["boolean", "null"],
                },
                "width": {"type": "number"},
                "x": {"type": "number"},
                "y": {"type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "cmd_image_imageSize",
        'photocraft: Image Size… (command `image.imageSize`). Params: {"width":number,"height":number,"units":"px|pt"="px" (points use the document\'s current resolution),"percent":%? (both sides; an explicit side wins),"resolution":ppi,"keepPrintSize":bool=false (with only a resolution: resample the pixels to keep the print size),"scaleStyles":bool=true (scale layer effects with the pixels),"resample":"automatic|preserveDetails|bicubicSmoother|bicubicSharper|bicubicAutomatic|bicubic|nearest|bilinear|lanczos|none"="bicubic"} → {width,height} (the document\'s size after the command; "none" changes the resolution only) Menu: Image. Needs an open document.',
        {
            "additionalProperties": True,
            "properties": {
                "height": {"type": "number"},
                "wait": {
                    "description": "Wait for a long command (filters, Content-Aware Fill, Photomerge, …) to finish (default\ntrue). With false it runs as a b",
                    "type": ["boolean", "null"],
                },
                "width": {"type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "cmd_layer_flattenImage",
        "photocraft: Flatten Image (command `layer.flattenImage`). Params: {} Menu: Layer. Needs an open document.",
        {
            "additionalProperties": True,
            "properties": {
                "wait": {
                    "description": "Wait for a long command (filters, Content-Aware Fill, Photomerge, …) to finish (default\ntrue). With false it runs as a b",
                    "type": ["boolean", "null"],
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "cmd_type_create",
        'photocraft: New Type Layer (command `type.create`). Params: {"x":px,"y":px (baseline anchor of point text),"text":str,"box":[x,y,w,h]? (paragraph text),"name":str?,"align":"left|center|right|justify…"?,"orientation":"horizontal|vertical"="horizontal", …character keys: "font","size":pt=12,"color",…} Menu: Layer > New. Needs an open document.',
        {
            "additionalProperties": True,
            "properties": {
                "align": {},
                "box": {"type": "array"},
                "color": {},
                "name": {"type": "string"},
                "orientation": {
                    "default": "horizontal",
                    "enum": ["horizontal", "vertical"],
                    "type": "string",
                },
                "size": {"default": 12, "type": "number"},
                "text": {"type": "string"},
                "wait": {
                    "description": "Wait for a long command (filters, Content-Aware Fill, Photomerge, …) to finish (default\ntrue). With false it runs as a b",
                    "type": ["boolean", "null"],
                },
                "x": {"type": "number"},
                "y": {"type": "number"},
            },
            "type": "object",
        },
        False,
    ),
)
