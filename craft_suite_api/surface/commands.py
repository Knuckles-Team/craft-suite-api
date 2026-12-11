"""The generated app command declarations (scripts/generate_command_tools.py)."""

from scion_sdk.surface_contracts import SurfaceLink, ToolStep, ToolUseContract

CONTRACTS = (
    ToolUseContract(
        "app-commands",
        (
            ToolStep("anicraft_cmd_doc_set_stage", params=(), result=("result",)),
            ToolStep("anicraft_cmd_draw_ellipse", params=(), result=("result",)),
            ToolStep("anicraft_cmd_draw_rect", params=(), result=("result",)),
            ToolStep("anicraft_cmd_file_export_png", params=(), result=("result",)),
            ToolStep("cadcraft_cmd_dimlinear", params=(), result=("result",)),
            ToolStep("cadcraft_cmd_layer_new", params=(), result=("result",)),
            ToolStep("cadcraft_cmd_pline", params=(), result=("result",)),
            ToolStep("cadcraft_cmd_text", params=(), result=("result",)),
            ToolStep("cadcraft_cmd_zoom_extents", params=(), result=("result",)),
            ToolStep("designcraft_cmd_frame_create", params=(), result=("result",)),
            ToolStep("designcraft_cmd_object_color", params=(), result=("result",)),
            ToolStep("designcraft_cmd_text_exitToFrame", params=(), result=("result",)),
            ToolStep("designcraft_cmd_text_selectStory", params=(), result=("result",)),
            ToolStep("designcraft_cmd_type_char", params=(), result=("result",)),
            ToolStep("effectcraft_cmd_comp_new", params=(), result=("result",)),
            ToolStep("effectcraft_cmd_comp_saveFrameAs", params=(), result=("result",)),
            ToolStep(
                "effectcraft_cmd_file_exportLottie", params=(), result=("result",)
            ),
            ToolStep("effectcraft_cmd_file_newProject", params=(), result=("result",)),
            ToolStep("effectcraft_cmd_layer_newSolid", params=(), result=("result",)),
            ToolStep("effectcraft_cmd_layer_newText", params=(), result=("result",)),
            ToolStep("effectcraft_cmd_renderQueue_add", params=(), result=("result",)),
            ToolStep(
                "effectcraft_cmd_renderQueue_render", params=(), result=("result",)
            ),
            ToolStep("figcraft_cmd_file_new", params=(), result=("result",)),
            ToolStep("figcraft_cmd_image_place", params=(), result=("result",)),
            ToolStep("filmcraft_cmd_file_exportMedia", params=(), result=("result",)),
            ToolStep("filmcraft_cmd_file_import", params=(), result=("result",)),
            ToolStep("filmcraft_cmd_file_newProject", params=(), result=("result",)),
            ToolStep(
                "filmcraft_cmd_file_newSequenceFromClip", params=(), result=("result",)
            ),
            ToolStep("filmcraft_cmd_graphics_newText", params=(), result=("result",)),
            ToolStep("filmcraft_cmd_timeline_trim", params=(), result=("result",)),
            ToolStep("lightcraft_cmd_develop_wb", params=(), result=("result",)),
            ToolStep(
                "photocraft_cmd_image_adjustments_exposure",
                params=(),
                result=("result",),
            ),
            ToolStep(
                "photocraft_cmd_image_adjustments_hueSaturation",
                params=(),
                result=("result",),
            ),
            ToolStep("photocraft_cmd_image_crop", params=(), result=("result",)),
            ToolStep("photocraft_cmd_image_imageSize", params=(), result=("result",)),
            ToolStep(
                "photocraft_cmd_layer_flattenImage", params=(), result=("result",)
            ),
            ToolStep("photocraft_cmd_type_create", params=(), result=("result",)),
            ToolStep("soundcraft_cmd_clip_gain", params=(), result=("result",)),
            ToolStep("soundcraft_cmd_edit_fades_create", params=(), result=("result",)),
            ToolStep("vectorcraft_cmd_file_new", params=(), result=("result",)),
            ToolStep("wordcraft_cmd_insert_picture", params=(), result=("result",)),
            ToolStep("wordcraft_cmd_para_heading1", params=(), result=("result",)),
            ToolStep("wordcraft_cmd_para_style", params=(), result=("result",)),
            ToolStep("wordcraft_cmd_text_newParagraph", params=(), result=("result",)),
        ),
        "Run the app command tools the prompts name.",
    ),
)

LINKS = (
    SurfaceLink(
        "app-commands",
        tools=(
            "anicraft_cmd_doc_set_stage",
            "anicraft_cmd_draw_ellipse",
            "anicraft_cmd_draw_rect",
            "anicraft_cmd_file_export_png",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=(
            "cadcraft_cmd_dimlinear",
            "cadcraft_cmd_layer_new",
            "cadcraft_cmd_pline",
            "cadcraft_cmd_text",
            "cadcraft_cmd_zoom_extents",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=(
            "designcraft_cmd_frame_create",
            "designcraft_cmd_object_color",
            "designcraft_cmd_text_exitToFrame",
            "designcraft_cmd_text_selectStory",
            "designcraft_cmd_type_char",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=(
            "effectcraft_cmd_comp_new",
            "effectcraft_cmd_comp_saveFrameAs",
            "effectcraft_cmd_file_exportLottie",
            "effectcraft_cmd_file_newProject",
            "effectcraft_cmd_layer_newSolid",
            "effectcraft_cmd_layer_newText",
            "effectcraft_cmd_renderQueue_add",
            "effectcraft_cmd_renderQueue_render",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=("figcraft_cmd_file_new", "figcraft_cmd_image_place"),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=(
            "filmcraft_cmd_file_exportMedia",
            "filmcraft_cmd_file_import",
            "filmcraft_cmd_file_newProject",
            "filmcraft_cmd_file_newSequenceFromClip",
            "filmcraft_cmd_graphics_newText",
            "filmcraft_cmd_timeline_trim",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=("lightcraft_cmd_develop_wb",),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=(
            "photocraft_cmd_image_adjustments_exposure",
            "photocraft_cmd_image_adjustments_hueSaturation",
            "photocraft_cmd_image_crop",
            "photocraft_cmd_image_imageSize",
            "photocraft_cmd_layer_flattenImage",
            "photocraft_cmd_type_create",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=("soundcraft_cmd_clip_gain", "soundcraft_cmd_edit_fades_create"),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=("vectorcraft_cmd_file_new",),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
    SurfaceLink(
        "app-commands",
        tools=(
            "wordcraft_cmd_insert_picture",
            "wordcraft_cmd_para_heading1",
            "wordcraft_cmd_para_style",
            "wordcraft_cmd_text_newParagraph",
        ),
        prompts=("craft-suite-operator",),
        skills=(),
    ),
)
