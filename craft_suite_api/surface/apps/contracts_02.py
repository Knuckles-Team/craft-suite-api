"""App functionality tool-use contracts, in served order (part 1)."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

APP_CONTRACTS = (
    ToolUseContract(
        "anicraft-use",
        (
            ToolStep(
                "anicraft_anicraft_document",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("anicraft_anicraft_commands", params=(), result=("result",)),
            ToolStep("anicraft_anicraft_run", params=(), result=("result",)),
            ToolStep("anicraft_anicraft_run_script", params=(), result=("result",)),
            ToolStep("anicraft_anicraft_render", params=(), result=("result",)),
        ),
        "Use the anicraft app tools of its prompts.",
    ),
    ToolUseContract(
        "cadcraft-use",
        (
            ToolStep(
                "cadcraft_new_drawing",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("cadcraft_list_commands", params=(), result=("result",)),
            ToolStep("cadcraft_execute", params=(), result=("result",)),
            ToolStep("cadcraft_inspect_drawing", params=(), result=("result",)),
            ToolStep("cadcraft_query_entities", params=(), result=("result",)),
            ToolStep("cadcraft_find_text", params=(), result=("result",)),
            ToolStep("cadcraft_script", params=(), result=("result",)),
            ToolStep("cadcraft_command_line", params=(), result=("result",)),
            ToolStep("cadcraft_save", params=(), result=("result",)),
        ),
        "Use the cadcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "craft-anything-use",
        (
            ToolStep(
                "craftanything_core_brief_write",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("craftanything_core_plan_update", params=(), result=("result",)),
            ToolStep("craftanything_core_targets_list", params=(), result=("result",)),
            ToolStep("craftanything_core_evidence_show", params=(), result=("result",)),
            ToolStep(
                "craftanything_core_evidence_browse", params=(), result=("result",)
            ),
            ToolStep("craftanything_core_unknowns_show", params=(), result=("result",)),
            ToolStep("craftanything_core_report_write", params=(), result=("result",)),
            ToolStep("craftanything_core_report_save", params=(), result=("result",)),
            ToolStep("craftanything_core_handoff_write", params=(), result=("result",)),
        ),
        "Use the craft-anything app tools of its prompts.",
    ),
    ToolUseContract(
        "deckcraft-use",
        (
            ToolStep(
                "deckcraft_new_presentation",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("deckcraft_add_slide", params=(), result=("result",)),
            ToolStep("deckcraft_add_text_box", params=(), result=("result",)),
            ToolStep("deckcraft_inspect_document", params=(), result=("result",)),
            ToolStep("deckcraft_add_shape", params=(), result=("result",)),
            ToolStep("deckcraft_insert_chart", params=(), result=("result",)),
            ToolStep("deckcraft_render_slide", params=(), result=("result",)),
            ToolStep("deckcraft_export", params=(), result=("result",)),
            ToolStep("deckcraft_save_presentation", params=(), result=("result",)),
        ),
        "Use the deckcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "designcraft-use",
        (
            ToolStep(
                "designcraft_new_document",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("designcraft_place_image", params=(), result=("result",)),
            ToolStep("designcraft_set_story_text", params=(), result=("result",)),
            ToolStep("designcraft_open_document", params=(), result=("result",)),
            ToolStep("designcraft_inspect_document", params=(), result=("result",)),
            ToolStep("designcraft_get_story", params=(), result=("result",)),
            ToolStep("designcraft_list_commands", params=(), result=("result",)),
            ToolStep("designcraft_execute", params=(), result=("result",)),
            ToolStep("designcraft_batch", params=(), result=("result",)),
        ),
        "Use the designcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "effectcraft-use",
        (
            ToolStep(
                "effectcraft_open_project",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("effectcraft_get_comp", params=(), result=("result",)),
            ToolStep("effectcraft_add_effect", params=(), result=("result",)),
            ToolStep("effectcraft_get_layer", params=(), result=("result",)),
            ToolStep("effectcraft_get_property", params=(), result=("result",)),
            ToolStep("effectcraft_add_keyframe", params=(), result=("result",)),
            ToolStep("effectcraft_list_commands", params=(), result=("result",)),
            ToolStep("effectcraft_execute_command", params=(), result=("result",)),
            ToolStep("effectcraft_run_script", params=(), result=("result",)),
        ),
        "Use the effectcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "figcraft-use",
        (
            ToolStep(
                "figcraft_inspect_document",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("figcraft_create_node", params=(), result=("result",)),
            ToolStep("figcraft_set_properties", params=(), result=("result",)),
            ToolStep("figcraft_get_node", params=(), result=("result",)),
            ToolStep("figcraft_select", params=(), result=("result",)),
            ToolStep("figcraft_list_commands", params=(), result=("result",)),
            ToolStep("figcraft_run_command", params=(), result=("result",)),
            ToolStep("figcraft_batch", params=(), result=("result",)),
        ),
        "Use the figcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "filmcraft-use",
        (
            ToolStep(
                "filmcraft_media_import",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("filmcraft_project_inspect", params=(), result=("result",)),
            ToolStep("filmcraft_sequence_inspect", params=(), result=("result",)),
            ToolStep("filmcraft_command_list", params=(), result=("result",)),
            ToolStep("filmcraft_command_run", params=(), result=("result",)),
            ToolStep("filmcraft_render_frame", params=(), result=("result",)),
            ToolStep("filmcraft_doc_inspect", params=(), result=("result",)),
        ),
        "Use the filmcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "gridcraft-use",
        (
            ToolStep(
                "gridcraft_new_workbook",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("gridcraft_open_workbook", params=(), result=("result",)),
            ToolStep("gridcraft_write_range", params=(), result=("result",)),
            ToolStep("gridcraft_read_range", params=(), result=("result",)),
            ToolStep("gridcraft_evaluate_formula", params=(), result=("result",)),
            ToolStep("gridcraft_create_table", params=(), result=("result",)),
            ToolStep("gridcraft_list_commands", params=(), result=("result",)),
            ToolStep("gridcraft_list_functions", params=(), result=("result",)),
            ToolStep("gridcraft_execute_command", params=(), result=("result",)),
        ),
        "Use the gridcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "lightcraft-use",
        (
            ToolStep(
                "lightcraft_import",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("lightcraft_get_develop", params=(), result=("result",)),
            ToolStep("lightcraft_set_develop", params=(), result=("result",)),
            ToolStep("lightcraft_query_photos", params=(), result=("result",)),
            ToolStep("lightcraft_select_photos", params=(), result=("result",)),
            ToolStep("lightcraft_list_controls", params=(), result=("result",)),
            ToolStep("lightcraft_list_commands", params=(), result=("result",)),
            ToolStep("lightcraft_command_list", params=(), result=("result",)),
            ToolStep("lightcraft_command_batch", params=(), result=("result",)),
        ),
        "Use the lightcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "mailcraft-use",
        (
            ToolStep(
                "mailcraft_open_mailbox",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("mailcraft_status", params=(), result=("result",)),
            ToolStep("mailcraft_inspect_mailbox", params=(), result=("result",)),
            ToolStep("mailcraft_list_folders", params=(), result=("result",)),
            ToolStep("mailcraft_list_messages", params=(), result=("result",)),
            ToolStep("mailcraft_read_message", params=(), result=("result",)),
            ToolStep("mailcraft_list_contacts", params=(), result=("result",)),
            ToolStep("mailcraft_send_message", params=(), result=("result",)),
            ToolStep("mailcraft_save_mailbox", params=(), result=("result",)),
        ),
        "Use the mailcraft app tools of its prompts.",
    ),
    ToolUseContract(
        "materialcraft-use",
        (
            ToolStep(
                "materialcraft_graph_new",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("materialcraft_library_list", params=(), result=("result",)),
            ToolStep("materialcraft_node_add", params=(), result=("result",)),
            ToolStep("materialcraft_package_open", params=(), result=("result",)),
            ToolStep("materialcraft_view_render", params=(), result=("result",)),
            ToolStep("materialcraft_outputs_export", params=(), result=("result",)),
            ToolStep("materialcraft_command_list", params=(), result=("result",)),
            ToolStep("materialcraft_command_run", params=(), result=("result",)),
            ToolStep("materialcraft_command_batch", params=(), result=("result",)),
        ),
        "Use the materialcraft app tools of its prompts.",
    ),
)
