"""App functionality tool-use contracts, in served order (part 2)."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

APP_CONTRACTS = (
    ToolUseContract(
        "pdfcraft-use",
        (
            ToolStep(
                "pdfcraft_doc_inspect",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("pdfcraft_command_list", params=(), result=("result",)),
            ToolStep("pdfcraft_command_run", params=(), result=("result",)),
            ToolStep("pdfcraft_form_detect_fields", params=(), result=("result",)),
            ToolStep("pdfcraft_form_fields", params=(), result=("result",)),
            ToolStep("pdfcraft_form_fill", params=(), result=("result",)),
            ToolStep("pdfcraft_redact_mark", params=(), result=("result",)),
            ToolStep("pdfcraft_redact_apply", params=(), result=("result",)),
            ToolStep("pdfcraft_doc_audit_redactions", params=(), result=("result",)),
            ToolStep("pdfcraft_text_extract", params=(), result=("result",)),
            ToolStep("pdfcraft_page_extract", params=(), result=("result",)),
            ToolStep("pdfcraft_doc_export_text", params=(), result=("result",)),
            ToolStep("pdfcraft_bookmark_list", params=(), result=("result",)),
            ToolStep("pdfcraft_bookmark_add", params=(), result=("result",)),
            ToolStep("pdfcraft_bookmark_set_page", params=(), result=("result",)),
            ToolStep("pdfcraft_ocr_status", params=(), result=("result",)),
            ToolStep("pdfcraft_ocr_recognize", params=(), result=("result",)),
        ),
        "Use the pdfcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "photocraft-use",
        (
            ToolStep(
                "photocraft_doc_open",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("photocraft_doc_inspect", params=(), result=("result",)),
            ToolStep("photocraft_command_list", params=(), result=("result",)),
            ToolStep("photocraft_doc_export", params=(), result=("result",)),
            ToolStep("photocraft_doc_export_layers", params=(), result=("result",)),
            ToolStep("photocraft_session_list", params=(), result=("result",)),
            ToolStep("photocraft_doc_select", params=(), result=("result",)),
        ),
        "Use the photocraft app tools of its prompts.",
    ),
    ToolUseContract(
        "solidcraft-use",
        (
            ToolStep(
                "solidcraft_new_design",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("solidcraft_list_commands", params=(), result=("result",)),
            ToolStep("solidcraft_execute", params=(), result=("result",)),
            ToolStep("solidcraft_set_parameter", params=(), result=("result",)),
            ToolStep("solidcraft_check_parameters", params=(), result=("result",)),
            ToolStep("solidcraft_inspect_design", params=(), result=("result",)),
            ToolStep("solidcraft_measure", params=(), result=("result",)),
            ToolStep("solidcraft_body_topology", params=(), result=("result",)),
            ToolStep("solidcraft_export", params=(), result=("result",)),
        ),
        "Use the solidcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "soundcraft-use",
        (
            ToolStep(
                "soundcraft_new_session",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("soundcraft_inspect_session", params=(), result=("result",)),
            ToolStep("soundcraft_bounce_mix", params=(), result=("result",)),
            ToolStep("soundcraft_import_audio", params=(), result=("result",)),
            ToolStep("soundcraft_save_session", params=(), result=("result",)),
            ToolStep("soundcraft_list_commands", params=(), result=("result",)),
            ToolStep("soundcraft_execute", params=(), result=("result",)),
        ),
        "Use the soundcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "texturecraft-use",
        (
            ToolStep(
                "texturecraft_project_new",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("texturecraft_mesh_import", params=(), result=("result",)),
            ToolStep("texturecraft_bake", params=(), result=("result",)),
            ToolStep("texturecraft_project_open", params=(), result=("result",)),
            ToolStep("texturecraft_viewport_render", params=(), result=("result",)),
            ToolStep("texturecraft_textures_export", params=(), result=("result",)),
            ToolStep("texturecraft_command_list", params=(), result=("result",)),
            ToolStep("texturecraft_command_run", params=(), result=("result",)),
            ToolStep("texturecraft_command_batch", params=(), result=("result",)),
        ),
        "Use the texturecraft app tools of its prompts.",
    ),
    ToolUseContract(
        "vectorcraft-use",
        (
            ToolStep(
                "vectorcraft_inspect_document",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("vectorcraft_draw_shape", params=(), result=("result",)),
            ToolStep("vectorcraft_draw_path", params=(), result=("result",)),
            ToolStep("vectorcraft_select_tool", params=(), result=("result",)),
            ToolStep("vectorcraft_pathfinder", params=(), result=("result",)),
            ToolStep("vectorcraft_transform", params=(), result=("result",)),
            ToolStep("vectorcraft_export", params=(), result=("result",)),
            ToolStep("vectorcraft_render_preview", params=(), result=("result",)),
        ),
        "Use the vectorcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "wordcraft-use",
        (
            ToolStep(
                "wordcraft_new_document",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("wordcraft_type_text", params=(), result=("result",)),
            ToolStep("wordcraft_select_text", params=(), result=("result",)),
            ToolStep("wordcraft_inspect_document", params=(), result=("result",)),
            ToolStep("wordcraft_list_commands", params=(), result=("result",)),
            ToolStep("wordcraft_execute", params=(), result=("result",)),
            ToolStep("wordcraft_open_document", params=(), result=("result",)),
            ToolStep("wordcraft_get_text", params=(), result=("result",)),
            ToolStep("wordcraft_save_document", params=(), result=("result",)),
        ),
        "Use the wordcraft app tools of its prompts.",
    ),
)
