"""Backend tag tool-use contracts, in served order (part 1)."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

CONTRACTS = (
    ToolUseContract(
        "backend-api-keys",
        (
            ToolStep(
                "craft_suite_create_api_key_handler",
                params=(),
                result=("api_key",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_list_api_keys_handler", params=(), result=("api_keys",)
            ),
            ToolStep("craft_suite_get_api_key_handler", params=(), result=("api_key",)),
            ToolStep(
                "craft_suite_update_api_key_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_delete_api_key_handler", params=(), result=("success",)
            ),
        ),
    ),
    ToolUseContract(
        "backend-analytics",
        (
            ToolStep(
                "craft_suite_log_app_active_user_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_log_app_active_user_json_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_log_browser_session_handler",
                params=(),
                result=("log_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-app-state",
        (
            ToolStep(
                "craft_suite_get_app_state_handler",
                params=(),
                result=("is_banned",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-beta-keys",
        (
            ToolStep(
                "craft_suite_create_beta_keys_handler",
                params=(),
                result=("beta_keys",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_list_beta_keys_handler", params=(), result=("beta_keys",)
            ),
            ToolStep(
                "craft_suite_redeem_beta_key_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_edit_beta_key_distributed_flag_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_edit_beta_key_note_handler", params=(), result=("success",)
            ),
        ),
    ),
    ToolUseContract(
        "backend-billing",
        (
            ToolStep(
                "craft_suite_list_active_user_subscriptions_handler",
                params=(),
                result=("active_subscriptions",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_stripe_create_checkout_session_json_handler",
                params=(),
                result=("stripe_checkout_redirect_url",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-characters",
        (
            ToolStep(
                "craft_suite_create_character_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_edit_character_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_get_character_handler", params=(), result=("character",)
            ),
            ToolStep(
                "craft_suite_delete_character_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_list_characters_handler", params=(), result=("characters",)
            ),
        ),
    ),
    ToolUseContract(
        "backend-comments",
        (
            ToolStep(
                "craft_suite_delete_comment_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_list_comments_handler", params=(), result=("comments",)
            ),
            ToolStep(
                "craft_suite_create_comment_handler",
                params=(),
                result=("comment_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-cost-estimate",
        (
            ToolStep(
                "craft_suite_estimate_image_cost_handler",
                params=(),
                result=("cost_in_credits",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_estimate_video_cost_handler",
                params=(),
                result=("cost_in_credits",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-credits",
        (
            ToolStep(
                "craft_suite_get_session_credits_handler",
                params=(),
                result=("banked_credits",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-engine",
        (
            ToolStep(
                "craft_suite_enqueue_fbx_to_gltf_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-featured-items",
        (
            ToolStep(
                "craft_suite_create_featured_item_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_delete_featured_item_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_get_is_featured_item_handler",
                params=(),
                result=("is_featured",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-folders",
        (
            ToolStep(
                "craft_suite_create_folder_handler",
                params=(),
                result=("folder",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep("craft_suite_get_folder_handler", params=(), result=("folder",)),
            ToolStep(
                "craft_suite_delete_folder_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_color_code_folder_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_cover_image_folder_handler",
                params=(),
                result=("maybe_resolved_cover_media_file_token",),
            ),
            ToolStep(
                "craft_suite_rename_folder_handler", params=(), result=("success",)
            ),
            ToolStep("craft_suite_star_folder_handler", params=(), result=("success",)),
            ToolStep(
                "craft_suite_list_folders_handler", params=(), result=("folders",)
            ),
        ),
    ),
)
