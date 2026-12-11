"""Backend tag tool-use contracts, in served order (part 7)."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

CONTRACTS = (
    ToolUseContract(
        "backend-user-bookmarks",
        (
            ToolStep(
                "craft_suite_batch_get_user_bookmarks_handler",
                params=(),
                result=("bookmarks",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_create_user_bookmark_handler",
                params=(),
                result=("new_bookmark_count_for_entity",),
            ),
            ToolStep(
                "craft_suite_delete_user_bookmark_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_list_user_bookmarks_for_user_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_user_bookmarks_for_entity_handler",
                params=(),
                result=("success",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-user-ratings",
        (
            ToolStep(
                "craft_suite_batch_get_user_rating_handler",
                params=(),
                result=("ratings",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_set_user_rating_handler",
                params=(),
                result=("new_positive_rating_count_for_entity",),
            ),
            ToolStep(
                "craft_suite_get_user_rating_handler",
                params=(),
                result=("maybe_rating_value",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-user-referral-codes",
        (
            ToolStep(
                "craft_suite_delete_referral_code_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_create_referral_code_handler", params=(), result=("code",)
            ),
            ToolStep(
                "craft_suite_list_referral_codes_handler",
                params=(),
                result=("referral_codes",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-users",
        (
            ToolStep(
                "craft_suite_google_sso_handler",
                params=(),
                result=("maybe_user_display_name",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_create_account_handler",
                params=(),
                result=("signed_session",),
            ),
            ToolStep(
                "craft_suite_login_handler", params=(), result=("signed_session",)
            ),
            ToolStep("craft_suite_logout_handler", params=(), result=("success",)),
            ToolStep(
                "craft_suite_session_info_handler", params=(), result=("logged_in",)
            ),
            ToolStep(
                "craft_suite_session_token_info_handler",
                params=(),
                result=("maybe_signed_session",),
            ),
            ToolStep(
                "craft_suite_change_password_handler", params=(), result=("success",)
            ),
            ToolStep("craft_suite_edit_email_handler", params=(), result=("success",)),
            ToolStep(
                "craft_suite_edit_username_handler", params=(), result=("success",)
            ),
            ToolStep("craft_suite_get_profile_handler", params=(), result=("badges",)),
        ),
    ),
    ToolUseContract(
        "backend-video-info",
        (
            ToolStep(
                "craft_suite_video_info_notes_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_video_info_read_info_handler", params=(), result=("kind",)
            ),
            ToolStep(
                "craft_suite_video_info_upload_handler", params=(), result=("kind",)
            ),
        ),
    ),
    ToolUseContract(
        "backend-video-style-transfer",
        (
            ToolStep(
                "craft_suite_enqueue_video_style_transfer_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-web-referrals",
        (
            ToolStep(
                "craft_suite_log_web_referral_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-workflows",
        (
            ToolStep(
                "craft_suite_enqueue_live_portrait_workflow_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_enqueue_face_fusion_workflow_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_enqueue_studio_workflow_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_enqueue_video_style_transfer_workflow_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
)
