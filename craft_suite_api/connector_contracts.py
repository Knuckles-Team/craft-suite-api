"""The connector surface declarations (SCION-CONNECTOR-CONTROL-R916): tool-use contracts, links,
data locations, business roles and the declared upstream app tools. Generated once from the backend
description and the app snapshots; edit by hand afterwards."""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
    UpstreamTool,
)

CONTRACTS = (
    ToolUseContract(
        "activate-app-namespace",
        (
            ToolStep("registry_list_namespaces", params=(), result=("namespaces",)),
            ToolStep(
                "registry_activate",
                params=("namespace",),
                result=("namespace", "tools"),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("registry_status", params=(), result=("namespaces",)),
            ToolStep(
                "registry_deactivate", params=("namespace",), result=("namespace",)
            ),
        ),
        "Activate an app namespace before calling its tools, and release it afterwards.",
    ),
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
    ToolUseContract(
        "backend-folders-media-file-management",
        (
            ToolStep(
                "craft_suite_list_folder_media_files_handler",
                params=(),
                result=("maybe_cursor",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_bulk_add_folder_media_files_handler",
                params=(),
                result=("accepted_media_file_tokens",),
            ),
            ToolStep(
                "craft_suite_bulk_move_folder_media_files_handler",
                params=(),
                result=("accepted_media_file_tokens",),
            ),
            ToolStep(
                "craft_suite_bulk_remove_folder_media_files_handler",
                params=(),
                result=("removed_count",),
            ),
            ToolStep(
                "craft_suite_list_media_files_without_folder_handler",
                params=(),
                result=("maybe_cursor",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-folders-subfolder-management",
        (
            ToolStep(
                "craft_suite_list_subfolders_handler",
                params=(),
                result=("maybe_cursor",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_bulk_add_subfolders_handler",
                params=(),
                result=("accepted_subfolder_tokens",),
            ),
            ToolStep(
                "craft_suite_bulk_remove_subfolders_handler",
                params=(),
                result=("removed_count",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-images",
        (
            ToolStep(
                "craft_suite_generate_flux_1_dev_text_to_image_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_generate_flux_1_schnell_text_to_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_flux_pro_11_text_to_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_flux_pro_11_ultra_text_to_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_gpt_image_1_text_to_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_remove_image_background_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-images-angle",
        (
            ToolStep(
                "craft_suite_flux_2_lora_edit_image_angle_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_qwen_edit_2511_edit_image_angle_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-images-edit",
        (
            ToolStep(
                "craft_suite_seededit_3_edit_image_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_flux_pro_kontext_max_edit_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_gemini_25_flash_edit_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_gpt_image_1_edit_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_qwen_edit_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-images-inpaint",
        (
            ToolStep(
                "craft_suite_flux_dev_juggernaut_inpaint_image_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_flux_pro_1_inpaint_image_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-images-multi-function",
        (
            ToolStep(
                "craft_suite_bytedance_seedream_5_lite_multi_function_imag_7c3fad",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_bytedance_seedream_v4_multi_function_image_ge_71c88b",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_bytedance_seedream_v4p5_multi_function_image_50f852",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_gpt_image_1p5_multi_function_image_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_nano_banana_multi_function_image_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_nano_banana_2_multi_function_image_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_nano_banana_pro_multi_function_image_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-objects",
        (
            ToolStep(
                "craft_suite_generate_hunyuan_2_0_image_to_3d_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_generate_hunyuan_2_1_image_to_3d_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-objects-multi-function",
        (
            ToolStep(
                "craft_suite_generate_hunyuan3d_v3_multi_function_object_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-splats",
        (
            ToolStep(
                "craft_suite_generate_worldlabs_marble_0p1_mini_splat_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_generate_worldlabs_marble_0p1_plus_splat_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-video-multi-function",
        (
            ToolStep(
                "craft_suite_kling_2p5_turbo_pro_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_kling_2p6_pro_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_kling_3p0_pro_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_kling_3p0_standard_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_seedance_1p5_pro_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_seedance_2p0_multi_function_video_gen_handler",
                params=(),
                result=("all_inference_job_tokens",),
            ),
            ToolStep(
                "craft_suite_sora_2_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_sora_2_pro_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_veo_3p1_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_veo_3p1_fast_multi_function_video_gen_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-generate-videos",
        (
            ToolStep(
                "craft_suite_beeble_switchx_edit_video_gen_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_generate_kling_1_6_pro_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_kling_2_1_master_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_kling_2_1_pro_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_seedance_1_0_lite_image_to_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_seedance_1_0_pro_image_to_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_veo_2_image_to_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_veo_3_fast_image_to_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_generate_veo_3_image_to_video_handler",
                params=(),
                result=("inference_job_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-image-studio",
        (
            ToolStep(
                "craft_suite_upload_snapshot_media_file_handler",
                params=(),
                result=("snapshot_media_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-internal-minimax-jobs",
        (
            ToolStep(
                "craft_suite_mark_minimax_job_failure_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_mark_minimax_job_success_handler",
                params=(),
                result=("maybe_duration_millis",),
            ),
            ToolStep(
                "craft_suite_obtain_minimax_job_handler",
                params=(),
                result=("maybe_job",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-jobs",
        (
            ToolStep(
                "craft_suite_update_gpt_image_job_status_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_batch_get_inference_job_status_handler",
                params=(),
                result=("job_states",),
            ),
            ToolStep(
                "craft_suite_get_inference_job_status_handler",
                params=(),
                result=("state",),
            ),
            ToolStep(
                "craft_suite_terminate_inference_job_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_list_session_jobs_handler", params=(), result=("jobs",)
            ),
            ToolStep(
                "craft_suite_dismiss_finished_session_jobs_handler",
                params=(),
                result=("success",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-mcp-sessions",
        (
            ToolStep(
                "craft_suite_create_mcp_session_handler",
                params=(),
                result=("private_refresh_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_list_mcp_sessions_handler",
                params=(),
                result=("mcp_sessions",),
            ),
            ToolStep(
                "craft_suite_refresh_mcp_session_handler",
                params=(),
                result=("private_refresh_token",),
            ),
            ToolStep(
                "craft_suite_revoke_mcp_session_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_delete_mcp_session_handler", params=(), result=("success",)
            ),
        ),
    ),
    ToolUseContract(
        "backend-media-files",
        (
            ToolStep(
                "craft_suite_change_media_file_animation_type_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_batch_get_media_files_handler",
                params=(),
                result=("media_files",),
            ),
            ToolStep(
                "craft_suite_list_media_files_by_batch_token_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_batch_generated_redux_media_files_handler",
                params=(),
                result=("media_files",),
            ),
            ToolStep(
                "craft_suite_list_media_files_by_job_handler",
                params=(),
                result=("media_files",),
            ),
            ToolStep(
                "craft_suite_set_media_file_cover_image_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_change_media_file_engine_category_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_get_media_file_handler", params=(), result=("media_file",)
            ),
            ToolStep(
                "craft_suite_delete_media_file_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_list_media_files_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_media_files_for_user_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_featured_media_files_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_pinned_media_files_handler",
                params=(),
                result=("results",),
            ),
            ToolStep(
                "craft_suite_list_session_mesh_media_files_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_session_project_media_files_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_rename_media_file_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_search_featured_media_files_handler",
                params=(),
                result=("results",),
            ),
            ToolStep(
                "craft_suite_search_session_media_files_handler",
                params=(),
                result=("results",),
            ),
            ToolStep(
                "craft_suite_list_session_splat_media_files_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_change_media_file_visibility_handler",
                params=(),
                result=("success",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-media-files-projects",
        (
            ToolStep(
                "craft_suite_upload_new_editor_2d_project_handler",
                params=(),
                result=("media_file_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_upload_updated_editor_2d_project_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_new_mood_board_project_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_updated_mood_board_project_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_new_scene_3d_project_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_updated_scene_3d_project_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_new_video_timeline_project_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_updated_video_timeline_project_handler",
                params=(),
                result=("media_file_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-media-files-upload",
        (
            ToolStep(
                "craft_suite_upload_audio_media_file_handler",
                params=(),
                result=("media_file_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_upload_image_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_new_engine_asset_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_new_scene_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_new_video_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_pmx_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_saved_scene_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_scene_snapshot_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_spz_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_upload_studio_shot_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-media-files-deprecated",
        (
            ToolStep(
                "craft_suite_upload_media_file_handler",
                params=(),
                result=("media_file_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_upload_video_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-misc",
        (
            ToolStep(
                "craft_suite_status_alert_handler",
                params=(),
                result=("maybe_alert",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-model-downloads",
        (
            ToolStep(
                "craft_suite_enqueue_gptsovits_model_download_handler",
                params=(),
                result=("job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-model-weights",
        (
            ToolStep(
                "craft_suite_list_weights_by_user_handler",
                params=(),
                result=("pagination",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_list_available_weights_handler",
                params=(),
                result=("pagination",),
            ),
            ToolStep(
                "craft_suite_list_featured_weights_handler",
                params=(),
                result=("results",),
            ),
            ToolStep(
                "craft_suite_list_pinned_weights_handler",
                params=(),
                result=("results",),
            ),
            ToolStep(
                "craft_suite_search_model_weights_http_get_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_search_model_weights_http_post_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_get_weight_handler", params=(), result=("cover_image",)
            ),
            ToolStep(
                "craft_suite_update_weight_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_delete_weight_handler", params=(), result=("success",)
            ),
            ToolStep(
                "craft_suite_set_model_weight_cover_image_handler",
                params=(),
                result=("success",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-moderation",
        (
            ToolStep(
                "craft_suite_moderation_ban_user_handler",
                params=(),
                result=("success",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_moderation_send_alert_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_moderator_list_databox_dashboards_handler",
                params=(),
                result=("databoards",),
            ),
            ToolStep(
                "craft_suite_moderation_list_debug_logs_for_token_handler",
                params=(),
                result=("debug_logs",),
            ),
            ToolStep(
                "craft_suite_moderation_list_all_debug_logs_handler",
                params=(),
                result=("debug_logs",),
            ),
            ToolStep(
                "craft_suite_moderation_list_debug_logs_for_user_handler",
                params=(),
                result=("debug_logs",),
            ),
            ToolStep(
                "craft_suite_moderation_get_job_by_token_handler",
                params=(),
                result=("job",),
            ),
            ToolStep("craft_suite_list_user_jobs_handler", params=(), result=("jobs",)),
            ToolStep(
                "craft_suite_moderator_list_staff_audit_logs_handler",
                params=(),
                result=("audit_logs",),
            ),
            ToolStep(
                "craft_suite_moderator_get_token_info_handler",
                params=(),
                result=("maybe_payload",),
            ),
            ToolStep(
                "craft_suite_moderator_list_top_spenders_handler",
                params=(),
                result=("maybe_next_offset",),
            ),
            ToolStep(
                "craft_suite_moderator_user_daily_spends_handler",
                params=(),
                result=("maybe_next_offset",),
            ),
            ToolStep(
                "craft_suite_moderator_change_user_email_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_moderator_list_email_address_changes_for_user_52fc26",
                params=(),
                result=("changes",),
            ),
            ToolStep(
                "craft_suite_moderator_list_all_available_user_feature_fla_75302d",
                params=(),
                result=("display_name",),
            ),
            ToolStep(
                "craft_suite_moderator_list_user_feature_flags_handler",
                params=(),
                result=("display_name",),
            ),
            ToolStep(
                "craft_suite_moderator_edit_user_feature_flags_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_moderator_list_global_user_referrals_handler",
                params=(),
                result=("maybe_cursor",),
            ),
            ToolStep(
                "craft_suite_moderator_list_user_referrals_for_user_handler",
                params=(),
                result=("maybe_cursor",),
            ),
            ToolStep(
                "craft_suite_moderator_user_session_impersonation_request_handler",
                params=(),
                result=("password_token",),
            ),
            ToolStep(
                "craft_suite_moderator_list_user_session_impersonation_req_7e0981",
                params=(),
                result=("impersonation_requests",),
            ),
            ToolStep(
                "craft_suite_moderator_list_user_session_impersonation_req_9d44f9",
                params=(),
                result=("impersonation_requests",),
            ),
            ToolStep(
                "craft_suite_moderator_list_user_spend_events_handler",
                params=(),
                result=("events",),
            ),
            ToolStep(
                "craft_suite_moderator_reengagement_list_handler",
                params=(),
                result=("candidates",),
            ),
            ToolStep(
                "craft_suite_moderator_get_user_spend_summary_handler",
                params=(),
                result=("maybe_summary",),
            ),
            ToolStep(
                "craft_suite_moderator_top_users_list_handler",
                params=(),
                result=("maybe_next_offset",),
            ),
            ToolStep(
                "craft_suite_moderator_get_user_stripe_customer_ids_handler",
                params=(),
                result=("customer_ids",),
            ),
            ToolStep(
                "craft_suite_moderator_list_users_by_signup_date_handler",
                params=(),
                result=("next_cursor",),
            ),
            ToolStep(
                "craft_suite_moderator_list_subscribing_users_by_signup_da_d3b6a3",
                params=(),
                result=("next_cursor",),
            ),
            ToolStep(
                "craft_suite_moderator_user_lookup_handler",
                params=(),
                result=("maybe_user",),
            ),
            ToolStep(
                "craft_suite_moderator_user_lookup_by_stripe_customer_id_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_moderator_create_wallet_for_user_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_moderator_get_wallet_handler",
                params=(),
                result=("maybe_wallet",),
            ),
            ToolStep(
                "craft_suite_moderator_add_banked_balance_to_wallet_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_list_wallet_ledger_entries_by_wallet_handler",
                params=(),
                result=("entries",),
            ),
            ToolStep(
                "craft_suite_moderator_get_wallet_ledger_entry_handler",
                params=(),
                result=("maybe_entry",),
            ),
            ToolStep(
                "craft_suite_list_user_wallets_handler", params=(), result=("success",)
            ),
        ),
    ),
    ToolUseContract(
        "backend-omni-api",
        (
            ToolStep(
                "craft_suite_omni_api_image_generate_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_omni_api_video_generate_handler",
                params=(),
                result=("all_job_tokens",),
            ),
            ToolStep(
                "craft_suite_omni_api_batch_get_job_status_handler",
                params=(),
                result=("job_states",),
            ),
            ToolStep(
                "craft_suite_omni_api_get_job_status_handler",
                params=(),
                result=("state",),
            ),
            ToolStep(
                "craft_suite_omni_upload_audio_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_omni_upload_image_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
            ToolStep(
                "craft_suite_omni_upload_video_media_file_handler",
                params=(),
                result=("media_file_token",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-omni-gen",
        (
            ToolStep(
                "craft_suite_omni_gen_audio_cost_handler",
                params=(),
                result=("cost_in_credits",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_omni_gen_image_cost_handler",
                params=(),
                result=("cost_in_credits",),
            ),
            ToolStep(
                "craft_suite_omni_gen_mesh_cost_handler",
                params=(),
                result=("cost_in_credits",),
            ),
            ToolStep(
                "craft_suite_omni_gen_splat_cost_handler",
                params=(),
                result=("cost_in_credits",),
            ),
            ToolStep(
                "craft_suite_omni_gen_video_cost_handler",
                params=(),
                result=("cost_in_credits",),
            ),
            ToolStep(
                "craft_suite_omni_gen_audio_generate_handler",
                params=(),
                result=("all_job_tokens",),
            ),
            ToolStep(
                "craft_suite_omni_gen_image_generate_handler",
                params=(),
                result=("inference_job_token",),
            ),
            ToolStep(
                "craft_suite_omni_gen_mesh_generate_handler",
                params=(),
                result=("all_job_tokens",),
            ),
            ToolStep(
                "craft_suite_omni_gen_splat_generate_handler",
                params=(),
                result=("all_job_tokens",),
            ),
            ToolStep(
                "craft_suite_omni_gen_video_generate_handler",
                params=(),
                result=("all_job_tokens",),
            ),
            ToolStep(
                "craft_suite_omni_gen_audio_models_handler",
                params=(),
                result=("models",),
            ),
            ToolStep(
                "craft_suite_omni_gen_image_models_handler",
                params=(),
                result=("models",),
            ),
            ToolStep(
                "craft_suite_omni_gen_mesh_models_handler",
                params=(),
                result=("models",),
            ),
            ToolStep(
                "craft_suite_omni_gen_splat_models_handler",
                params=(),
                result=("models",),
            ),
            ToolStep(
                "craft_suite_omni_gen_video_models_handler",
                params=(),
                result=("models",),
            ),
        ),
    ),
    ToolUseContract(
        "backend-prompts",
        (
            ToolStep(
                "craft_suite_batch_get_prompts_handler",
                params=(),
                result=("prompts",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
            ToolStep(
                "craft_suite_create_prompt_handler", params=(), result=("prompt_token",)
            ),
            ToolStep("craft_suite_get_prompt_handler", params=(), result=("prompt",)),
        ),
    ),
    ToolUseContract(
        "backend-stats",
        (
            ToolStep(
                "craft_suite_get_unified_queue_stats_handler",
                params=(),
                result=("cache_time",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-subscriptions",
        (
            ToolStep(
                "craft_suite_get_session_subscription_handler",
                params=(),
                result=("active_subscription",),
                refusals=(
                    Refusal("BACKEND_NOT_CONFIGURED", "the backend base URL is unset"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-tts",
        (
            ToolStep(
                "craft_suite_enqueue_infer_tts_handler",
                params=(),
                result=("inference_job_token",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "backend-tags",
        (
            ToolStep(
                "craft_suite_bulk_add_tags_handler",
                params=(),
                result=("accepted_media_file_tokens",),
                refusals=(
                    Refusal("WRITES_DISABLED", "backend writes are not enabled"),
                ),
            ),
            ToolStep(
                "craft_suite_bulk_set_tags_handler",
                params=(),
                result=("accepted_media_file_tokens",),
            ),
            ToolStep(
                "craft_suite_list_tags_handler", params=(), result=("maybe_cursor",)
            ),
            ToolStep(
                "craft_suite_add_media_file_tags_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_clear_media_file_tags_handler",
                params=(),
                result=("removed_count",),
            ),
            ToolStep(
                "craft_suite_list_media_file_tags_handler",
                params=(),
                result=("success",),
            ),
            ToolStep(
                "craft_suite_set_media_file_tags_handler",
                params=(),
                result=("removed_count",),
            ),
            ToolStep(
                "craft_suite_bulk_list_media_file_tags_handler",
                params=(),
                result=("media_files",),
            ),
            ToolStep(
                "craft_suite_list_tagged_media_files_handler",
                params=(),
                result=("maybe_cursor",),
            ),
            ToolStep(
                "craft_suite_list_untagged_media_files_handler",
                params=(),
                result=("maybe_cursor",),
            ),
            ToolStep(
                "craft_suite_list_media_files_with_tag_handler",
                params=(),
                result=("maybe_cursor",),
            ),
            ToolStep("craft_suite_rename_tag_handler", params=(), result=("success",)),
            ToolStep(
                "craft_suite_delete_tag_handler",
                params=(),
                result=("removed_link_count",),
            ),
        ),
    ),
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
    # BEGIN generated command contracts (scripts/generate_command_tools.py)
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
    # END generated command contracts (scripts/generate_command_tools.py)
)

LINKS = (
    SurfaceLink(
        "activate-app-namespace",
        tools=(
            "registry_list_namespaces",
            "registry_activate",
            "registry_status",
            "registry_deactivate",
        ),
        prompts=(
            "artcraft_specialist",
            "brand-designer",
            "craft-suite-operator",
            "marketing-asset-producer",
            "product-visualizer",
            "promo-video-editor",
            "sales-collateral-producer",
        ),
        skills=(),
    ),
    SurfaceLink(
        "backend-api-keys",
        tools=(
            "craft_suite_create_api_key_handler",
            "craft_suite_list_api_keys_handler",
            "craft_suite_get_api_key_handler",
            "craft_suite_update_api_key_handler",
            "craft_suite_delete_api_key_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-analytics",
        tools=(
            "craft_suite_log_app_active_user_handler",
            "craft_suite_log_app_active_user_json_handler",
            "craft_suite_log_browser_session_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-app-state",
        tools=("craft_suite_get_app_state_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-beta-keys",
        tools=(
            "craft_suite_create_beta_keys_handler",
            "craft_suite_list_beta_keys_handler",
            "craft_suite_redeem_beta_key_handler",
            "craft_suite_edit_beta_key_distributed_flag_handler",
            "craft_suite_edit_beta_key_note_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-billing",
        tools=(
            "craft_suite_list_active_user_subscriptions_handler",
            "craft_suite_stripe_create_checkout_session_json_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-characters",
        tools=(
            "craft_suite_create_character_handler",
            "craft_suite_edit_character_handler",
            "craft_suite_get_character_handler",
            "craft_suite_delete_character_handler",
            "craft_suite_list_characters_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-comments",
        tools=(
            "craft_suite_delete_comment_handler",
            "craft_suite_list_comments_handler",
            "craft_suite_create_comment_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-cost-estimate",
        tools=(
            "craft_suite_estimate_image_cost_handler",
            "craft_suite_estimate_video_cost_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-credits",
        tools=("craft_suite_get_session_credits_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-engine",
        tools=("craft_suite_enqueue_fbx_to_gltf_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-featured-items",
        tools=(
            "craft_suite_create_featured_item_handler",
            "craft_suite_delete_featured_item_handler",
            "craft_suite_get_is_featured_item_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-folders",
        tools=(
            "craft_suite_create_folder_handler",
            "craft_suite_get_folder_handler",
            "craft_suite_delete_folder_handler",
            "craft_suite_color_code_folder_handler",
            "craft_suite_cover_image_folder_handler",
            "craft_suite_rename_folder_handler",
            "craft_suite_star_folder_handler",
            "craft_suite_list_folders_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-folders-media-file-management",
        tools=(
            "craft_suite_list_folder_media_files_handler",
            "craft_suite_bulk_add_folder_media_files_handler",
            "craft_suite_bulk_move_folder_media_files_handler",
            "craft_suite_bulk_remove_folder_media_files_handler",
            "craft_suite_list_media_files_without_folder_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-folders-subfolder-management",
        tools=(
            "craft_suite_list_subfolders_handler",
            "craft_suite_bulk_add_subfolders_handler",
            "craft_suite_bulk_remove_subfolders_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-images",
        tools=(
            "craft_suite_generate_flux_1_dev_text_to_image_handler",
            "craft_suite_generate_flux_1_schnell_text_to_image_handler",
            "craft_suite_generate_flux_pro_11_text_to_image_handler",
            "craft_suite_generate_flux_pro_11_ultra_text_to_image_handler",
            "craft_suite_generate_gpt_image_1_text_to_image_handler",
            "craft_suite_remove_image_background_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-images-angle",
        tools=(
            "craft_suite_flux_2_lora_edit_image_angle_handler",
            "craft_suite_qwen_edit_2511_edit_image_angle_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-images-edit",
        tools=(
            "craft_suite_seededit_3_edit_image_handler",
            "craft_suite_flux_pro_kontext_max_edit_image_handler",
            "craft_suite_gemini_25_flash_edit_image_handler",
            "craft_suite_gpt_image_1_edit_image_handler",
            "craft_suite_qwen_edit_image_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-images-inpaint",
        tools=(
            "craft_suite_flux_dev_juggernaut_inpaint_image_handler",
            "craft_suite_flux_pro_1_inpaint_image_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-images-multi-function",
        tools=(
            "craft_suite_bytedance_seedream_5_lite_multi_function_imag_7c3fad",
            "craft_suite_bytedance_seedream_v4_multi_function_image_ge_71c88b",
            "craft_suite_bytedance_seedream_v4p5_multi_function_image_50f852",
            "craft_suite_gpt_image_1p5_multi_function_image_gen_handler",
            "craft_suite_nano_banana_multi_function_image_gen_handler",
            "craft_suite_nano_banana_2_multi_function_image_gen_handler",
            "craft_suite_nano_banana_pro_multi_function_image_gen_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-objects",
        tools=(
            "craft_suite_generate_hunyuan_2_0_image_to_3d_handler",
            "craft_suite_generate_hunyuan_2_1_image_to_3d_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-objects-multi-function",
        tools=("craft_suite_generate_hunyuan3d_v3_multi_function_object_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-splats",
        tools=(
            "craft_suite_generate_worldlabs_marble_0p1_mini_splat_handler",
            "craft_suite_generate_worldlabs_marble_0p1_plus_splat_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-video-multi-function",
        tools=(
            "craft_suite_kling_2p5_turbo_pro_multi_function_video_gen_handler",
            "craft_suite_kling_2p6_pro_multi_function_video_gen_handler",
            "craft_suite_kling_3p0_pro_multi_function_video_gen_handler",
            "craft_suite_kling_3p0_standard_multi_function_video_gen_handler",
            "craft_suite_seedance_1p5_pro_multi_function_video_gen_handler",
            "craft_suite_seedance_2p0_multi_function_video_gen_handler",
            "craft_suite_sora_2_multi_function_video_gen_handler",
            "craft_suite_sora_2_pro_multi_function_video_gen_handler",
            "craft_suite_veo_3p1_multi_function_video_gen_handler",
            "craft_suite_veo_3p1_fast_multi_function_video_gen_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-generate-videos",
        tools=(
            "craft_suite_beeble_switchx_edit_video_gen_handler",
            "craft_suite_generate_kling_1_6_pro_video_handler",
            "craft_suite_generate_kling_2_1_master_video_handler",
            "craft_suite_generate_kling_2_1_pro_video_handler",
            "craft_suite_generate_seedance_1_0_lite_image_to_video_handler",
            "craft_suite_generate_seedance_1_0_pro_image_to_video_handler",
            "craft_suite_generate_veo_2_image_to_video_handler",
            "craft_suite_generate_veo_3_fast_image_to_video_handler",
            "craft_suite_generate_veo_3_image_to_video_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-image-studio",
        tools=("craft_suite_upload_snapshot_media_file_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-internal-minimax-jobs",
        tools=(
            "craft_suite_mark_minimax_job_failure_handler",
            "craft_suite_mark_minimax_job_success_handler",
            "craft_suite_obtain_minimax_job_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-jobs",
        tools=(
            "craft_suite_update_gpt_image_job_status_handler",
            "craft_suite_batch_get_inference_job_status_handler",
            "craft_suite_get_inference_job_status_handler",
            "craft_suite_terminate_inference_job_handler",
            "craft_suite_list_session_jobs_handler",
            "craft_suite_dismiss_finished_session_jobs_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-mcp-sessions",
        tools=(
            "craft_suite_create_mcp_session_handler",
            "craft_suite_list_mcp_sessions_handler",
            "craft_suite_refresh_mcp_session_handler",
            "craft_suite_revoke_mcp_session_handler",
            "craft_suite_delete_mcp_session_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-media-files",
        tools=(
            "craft_suite_change_media_file_animation_type_handler",
            "craft_suite_batch_get_media_files_handler",
            "craft_suite_list_media_files_by_batch_token_handler",
            "craft_suite_list_batch_generated_redux_media_files_handler",
            "craft_suite_list_media_files_by_job_handler",
            "craft_suite_set_media_file_cover_image_handler",
            "craft_suite_change_media_file_engine_category_handler",
            "craft_suite_get_media_file_handler",
            "craft_suite_delete_media_file_handler",
            "craft_suite_list_media_files_handler",
            "craft_suite_list_media_files_for_user_handler",
            "craft_suite_list_featured_media_files_handler",
            "craft_suite_list_pinned_media_files_handler",
            "craft_suite_list_session_mesh_media_files_handler",
            "craft_suite_list_session_project_media_files_handler",
            "craft_suite_rename_media_file_handler",
            "craft_suite_search_featured_media_files_handler",
            "craft_suite_search_session_media_files_handler",
            "craft_suite_list_session_splat_media_files_handler",
            "craft_suite_change_media_file_visibility_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-media-files-projects",
        tools=(
            "craft_suite_upload_new_editor_2d_project_handler",
            "craft_suite_upload_updated_editor_2d_project_handler",
            "craft_suite_upload_new_mood_board_project_handler",
            "craft_suite_upload_updated_mood_board_project_handler",
            "craft_suite_upload_new_scene_3d_project_handler",
            "craft_suite_upload_updated_scene_3d_project_handler",
            "craft_suite_upload_new_video_timeline_project_handler",
            "craft_suite_upload_updated_video_timeline_project_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-media-files-upload",
        tools=(
            "craft_suite_upload_audio_media_file_handler",
            "craft_suite_upload_image_media_file_handler",
            "craft_suite_upload_new_engine_asset_media_file_handler",
            "craft_suite_upload_new_scene_media_file_handler",
            "craft_suite_upload_new_video_media_file_handler",
            "craft_suite_upload_pmx_media_file_handler",
            "craft_suite_upload_saved_scene_media_file_handler",
            "craft_suite_upload_scene_snapshot_media_file_handler",
            "craft_suite_upload_spz_media_file_handler",
            "craft_suite_upload_studio_shot_media_file_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-media-files-deprecated",
        tools=(
            "craft_suite_upload_media_file_handler",
            "craft_suite_upload_video_media_file_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-misc",
        tools=("craft_suite_status_alert_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-model-downloads",
        tools=("craft_suite_enqueue_gptsovits_model_download_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-model-weights",
        tools=(
            "craft_suite_list_weights_by_user_handler",
            "craft_suite_list_available_weights_handler",
            "craft_suite_list_featured_weights_handler",
            "craft_suite_list_pinned_weights_handler",
            "craft_suite_search_model_weights_http_get_handler",
            "craft_suite_search_model_weights_http_post_handler",
            "craft_suite_get_weight_handler",
            "craft_suite_update_weight_handler",
            "craft_suite_delete_weight_handler",
            "craft_suite_set_model_weight_cover_image_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-moderation",
        tools=(
            "craft_suite_moderation_ban_user_handler",
            "craft_suite_moderation_send_alert_handler",
            "craft_suite_moderator_list_databox_dashboards_handler",
            "craft_suite_moderation_list_debug_logs_for_token_handler",
            "craft_suite_moderation_list_all_debug_logs_handler",
            "craft_suite_moderation_list_debug_logs_for_user_handler",
            "craft_suite_moderation_get_job_by_token_handler",
            "craft_suite_list_user_jobs_handler",
            "craft_suite_moderator_list_staff_audit_logs_handler",
            "craft_suite_moderator_get_token_info_handler",
            "craft_suite_moderator_list_top_spenders_handler",
            "craft_suite_moderator_user_daily_spends_handler",
            "craft_suite_moderator_change_user_email_handler",
            "craft_suite_moderator_list_email_address_changes_for_user_52fc26",
            "craft_suite_moderator_list_all_available_user_feature_fla_75302d",
            "craft_suite_moderator_list_user_feature_flags_handler",
            "craft_suite_moderator_edit_user_feature_flags_handler",
            "craft_suite_moderator_list_global_user_referrals_handler",
            "craft_suite_moderator_list_user_referrals_for_user_handler",
            "craft_suite_moderator_user_session_impersonation_request_handler",
            "craft_suite_moderator_list_user_session_impersonation_req_7e0981",
            "craft_suite_moderator_list_user_session_impersonation_req_9d44f9",
            "craft_suite_moderator_list_user_spend_events_handler",
            "craft_suite_moderator_reengagement_list_handler",
            "craft_suite_moderator_get_user_spend_summary_handler",
            "craft_suite_moderator_top_users_list_handler",
            "craft_suite_moderator_get_user_stripe_customer_ids_handler",
            "craft_suite_moderator_list_users_by_signup_date_handler",
            "craft_suite_moderator_list_subscribing_users_by_signup_da_d3b6a3",
            "craft_suite_moderator_user_lookup_handler",
            "craft_suite_moderator_user_lookup_by_stripe_customer_id_handler",
            "craft_suite_moderator_create_wallet_for_user_handler",
            "craft_suite_moderator_get_wallet_handler",
            "craft_suite_moderator_add_banked_balance_to_wallet_handler",
            "craft_suite_list_wallet_ledger_entries_by_wallet_handler",
            "craft_suite_moderator_get_wallet_ledger_entry_handler",
            "craft_suite_list_user_wallets_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-omni-api",
        tools=(
            "craft_suite_omni_api_image_generate_handler",
            "craft_suite_omni_api_video_generate_handler",
            "craft_suite_omni_api_batch_get_job_status_handler",
            "craft_suite_omni_api_get_job_status_handler",
            "craft_suite_omni_upload_audio_media_file_handler",
            "craft_suite_omni_upload_image_media_file_handler",
            "craft_suite_omni_upload_video_media_file_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-omni-gen",
        tools=(
            "craft_suite_omni_gen_audio_cost_handler",
            "craft_suite_omni_gen_image_cost_handler",
            "craft_suite_omni_gen_mesh_cost_handler",
            "craft_suite_omni_gen_splat_cost_handler",
            "craft_suite_omni_gen_video_cost_handler",
            "craft_suite_omni_gen_audio_generate_handler",
            "craft_suite_omni_gen_image_generate_handler",
            "craft_suite_omni_gen_mesh_generate_handler",
            "craft_suite_omni_gen_splat_generate_handler",
            "craft_suite_omni_gen_video_generate_handler",
            "craft_suite_omni_gen_audio_models_handler",
            "craft_suite_omni_gen_image_models_handler",
            "craft_suite_omni_gen_mesh_models_handler",
            "craft_suite_omni_gen_splat_models_handler",
            "craft_suite_omni_gen_video_models_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-prompts",
        tools=(
            "craft_suite_batch_get_prompts_handler",
            "craft_suite_create_prompt_handler",
            "craft_suite_get_prompt_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-stats",
        tools=("craft_suite_get_unified_queue_stats_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-subscriptions",
        tools=("craft_suite_get_session_subscription_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-tts",
        tools=("craft_suite_enqueue_infer_tts_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-tags",
        tools=(
            "craft_suite_bulk_add_tags_handler",
            "craft_suite_bulk_set_tags_handler",
            "craft_suite_list_tags_handler",
            "craft_suite_add_media_file_tags_handler",
            "craft_suite_clear_media_file_tags_handler",
            "craft_suite_list_media_file_tags_handler",
            "craft_suite_set_media_file_tags_handler",
            "craft_suite_bulk_list_media_file_tags_handler",
            "craft_suite_list_tagged_media_files_handler",
            "craft_suite_list_untagged_media_files_handler",
            "craft_suite_list_media_files_with_tag_handler",
            "craft_suite_rename_tag_handler",
            "craft_suite_delete_tag_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-user-bookmarks",
        tools=(
            "craft_suite_batch_get_user_bookmarks_handler",
            "craft_suite_create_user_bookmark_handler",
            "craft_suite_delete_user_bookmark_handler",
            "craft_suite_list_user_bookmarks_for_user_handler",
            "craft_suite_list_user_bookmarks_for_entity_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-user-ratings",
        tools=(
            "craft_suite_batch_get_user_rating_handler",
            "craft_suite_set_user_rating_handler",
            "craft_suite_get_user_rating_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-user-referral-codes",
        tools=(
            "craft_suite_delete_referral_code_handler",
            "craft_suite_create_referral_code_handler",
            "craft_suite_list_referral_codes_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-users",
        tools=(
            "craft_suite_google_sso_handler",
            "craft_suite_create_account_handler",
            "craft_suite_login_handler",
            "craft_suite_logout_handler",
            "craft_suite_session_info_handler",
            "craft_suite_session_token_info_handler",
            "craft_suite_change_password_handler",
            "craft_suite_edit_email_handler",
            "craft_suite_edit_username_handler",
            "craft_suite_get_profile_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-video-info",
        tools=(
            "craft_suite_video_info_notes_handler",
            "craft_suite_video_info_read_info_handler",
            "craft_suite_video_info_upload_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-video-style-transfer",
        tools=("craft_suite_enqueue_video_style_transfer_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-web-referrals",
        tools=("craft_suite_log_web_referral_handler",),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "backend-workflows",
        tools=(
            "craft_suite_enqueue_live_portrait_workflow_handler",
            "craft_suite_enqueue_face_fusion_workflow_handler",
            "craft_suite_enqueue_studio_workflow_handler",
            "craft_suite_enqueue_video_style_transfer_workflow_handler",
        ),
        prompts=(),
        skills=("artcraft-starter",),
    ),
    SurfaceLink(
        "anicraft-use",
        tools=("anicraft_anicraft_document", "anicraft_anicraft_commands"),
        prompts=("anicraft-inspect_document",),
        skills=("anicraft", "anicraft-compose-frame"),
    ),
    SurfaceLink(
        "anicraft-use",
        tools=("anicraft_anicraft_commands", "anicraft_anicraft_run"),
        prompts=("anicraft-run_command",),
        skills=(),
    ),
    SurfaceLink(
        "anicraft-use",
        tools=("anicraft_anicraft_commands", "anicraft_anicraft_run_script"),
        prompts=("anicraft-run_script",),
        skills=(),
    ),
    SurfaceLink(
        "anicraft-use",
        tools=("anicraft_anicraft_document", "anicraft_anicraft_render"),
        prompts=("anicraft-render_frame",),
        skills=(),
    ),
    SurfaceLink(
        "cadcraft-use",
        tools=("cadcraft_new_drawing", "cadcraft_list_commands", "cadcraft_execute"),
        prompts=("cadcraft-create_drawing",),
        skills=("cadcraft", "cadcraft-product-drawing"),
    ),
    SurfaceLink(
        "cadcraft-use",
        tools=(
            "cadcraft_inspect_drawing",
            "cadcraft_query_entities",
            "cadcraft_find_text",
        ),
        prompts=("cadcraft-query_drawing",),
        skills=(),
    ),
    SurfaceLink(
        "cadcraft-use",
        tools=("cadcraft_script", "cadcraft_command_line", "cadcraft_save"),
        prompts=("cadcraft-script_drawing",),
        skills=(),
    ),
    SurfaceLink(
        "craft-anything-use",
        tools=(
            "craftanything_core_brief_write",
            "craftanything_core_plan_update",
            "craftanything_core_targets_list",
        ),
        prompts=("craft-anything-open_investigation",),
        skills=("craft-anything", "craft-anything-investigate-target"),
    ),
    SurfaceLink(
        "craft-anything-use",
        tools=(
            "craftanything_core_evidence_show",
            "craftanything_core_evidence_browse",
            "craftanything_core_unknowns_show",
        ),
        prompts=("craft-anything-gather_evidence",),
        skills=(),
    ),
    SurfaceLink(
        "craft-anything-use",
        tools=(
            "craftanything_core_report_write",
            "craftanything_core_report_save",
            "craftanything_core_handoff_write",
        ),
        prompts=("craft-anything-write_report",),
        skills=(),
    ),
    SurfaceLink(
        "deckcraft-use",
        tools=(
            "deckcraft_new_presentation",
            "deckcraft_add_slide",
            "deckcraft_add_text_box",
        ),
        prompts=("deckcraft-build_deck",),
        skills=("deckcraft", "deckcraft-product-pitch"),
    ),
    SurfaceLink(
        "deckcraft-use",
        tools=(
            "deckcraft_inspect_document",
            "deckcraft_add_shape",
            "deckcraft_insert_chart",
        ),
        prompts=("deckcraft-insert_content",),
        skills=(),
    ),
    SurfaceLink(
        "deckcraft-use",
        tools=(
            "deckcraft_render_slide",
            "deckcraft_export",
            "deckcraft_save_presentation",
        ),
        prompts=("deckcraft-export_deck",),
        skills=(),
    ),
    SurfaceLink(
        "designcraft-use",
        tools=(
            "designcraft_new_document",
            "designcraft_place_image",
            "designcraft_set_story_text",
        ),
        prompts=("designcraft-lay_out_document",),
        skills=("designcraft", "designcraft-social-post"),
    ),
    SurfaceLink(
        "designcraft-use",
        tools=(
            "designcraft_open_document",
            "designcraft_inspect_document",
            "designcraft_get_story",
        ),
        prompts=("designcraft-inspect_document",),
        skills=(),
    ),
    SurfaceLink(
        "designcraft-use",
        tools=("designcraft_list_commands", "designcraft_execute", "designcraft_batch"),
        prompts=("designcraft-run_commands",),
        skills=(),
    ),
    SurfaceLink(
        "effectcraft-use",
        tools=(
            "effectcraft_open_project",
            "effectcraft_get_comp",
            "effectcraft_add_effect",
        ),
        prompts=("effectcraft-build_composition",),
        skills=("effectcraft", "effectcraft-title-card"),
    ),
    SurfaceLink(
        "effectcraft-use",
        tools=(
            "effectcraft_get_layer",
            "effectcraft_get_property",
            "effectcraft_add_keyframe",
        ),
        prompts=("effectcraft-keyframe_property",),
        skills=(),
    ),
    SurfaceLink(
        "effectcraft-use",
        tools=(
            "effectcraft_list_commands",
            "effectcraft_execute_command",
            "effectcraft_run_script",
        ),
        prompts=("effectcraft-script_project",),
        skills=(),
    ),
    SurfaceLink(
        "figcraft-use",
        tools=(
            "figcraft_inspect_document",
            "figcraft_create_node",
            "figcraft_set_properties",
        ),
        prompts=("figcraft-create_figure",),
        skills=("figcraft", "figcraft-ad-banner"),
    ),
    SurfaceLink(
        "figcraft-use",
        tools=("figcraft_get_node", "figcraft_select", "figcraft_set_properties"),
        prompts=("figcraft-edit_layers",),
        skills=(),
    ),
    SurfaceLink(
        "figcraft-use",
        tools=("figcraft_list_commands", "figcraft_run_command", "figcraft_batch"),
        prompts=("figcraft-batch_edits",),
        skills=(),
    ),
    SurfaceLink(
        "filmcraft-use",
        tools=(
            "filmcraft_media_import",
            "filmcraft_project_inspect",
            "filmcraft_sequence_inspect",
        ),
        prompts=("filmcraft-import_and_sequence",),
        skills=("filmcraft", "filmcraft-cut-promo-video"),
    ),
    SurfaceLink(
        "filmcraft-use",
        tools=(
            "filmcraft_command_list",
            "filmcraft_command_run",
            "filmcraft_render_frame",
        ),
        prompts=("filmcraft-trim_sequence",),
        skills=(),
    ),
    SurfaceLink(
        "filmcraft-use",
        tools=(
            "filmcraft_project_inspect",
            "filmcraft_sequence_inspect",
            "filmcraft_doc_inspect",
        ),
        prompts=("filmcraft-inspect_project",),
        skills=(),
    ),
    SurfaceLink(
        "gridcraft-use",
        tools=(
            "gridcraft_new_workbook",
            "gridcraft_open_workbook",
            "gridcraft_write_range",
        ),
        prompts=("gridcraft-edit_workbook",),
        skills=("gridcraft", "gridcraft-price-list"),
    ),
    SurfaceLink(
        "gridcraft-use",
        tools=(
            "gridcraft_read_range",
            "gridcraft_evaluate_formula",
            "gridcraft_create_table",
        ),
        prompts=("gridcraft-analyse_data",),
        skills=(),
    ),
    SurfaceLink(
        "gridcraft-use",
        tools=(
            "gridcraft_list_commands",
            "gridcraft_list_functions",
            "gridcraft_execute_command",
        ),
        prompts=("gridcraft-run_commands",),
        skills=(),
    ),
    SurfaceLink(
        "lightcraft-use",
        tools=("lightcraft_import", "lightcraft_get_develop", "lightcraft_set_develop"),
        prompts=("lightcraft-develop_photo",),
        skills=("lightcraft", "lightcraft-develop-product-photo"),
    ),
    SurfaceLink(
        "lightcraft-use",
        tools=(
            "lightcraft_query_photos",
            "lightcraft_select_photos",
            "lightcraft_list_controls",
        ),
        prompts=("lightcraft-query_library",),
        skills=(),
    ),
    SurfaceLink(
        "lightcraft-use",
        tools=(
            "lightcraft_list_commands",
            "lightcraft_command_list",
            "lightcraft_command_batch",
        ),
        prompts=("lightcraft-run_commands",),
        skills=(),
    ),
    SurfaceLink(
        "mailcraft-use",
        tools=(
            "mailcraft_open_mailbox",
            "mailcraft_status",
            "mailcraft_inspect_mailbox",
        ),
        prompts=("mailcraft-open_mailbox",),
        skills=("mailcraft", "mailcraft-inspect-mailbox"),
    ),
    SurfaceLink(
        "mailcraft-use",
        tools=(
            "mailcraft_list_folders",
            "mailcraft_list_messages",
            "mailcraft_read_message",
        ),
        prompts=("mailcraft-read_messages",),
        skills=(),
    ),
    SurfaceLink(
        "mailcraft-use",
        tools=("mailcraft_list_contacts", "mailcraft_send_message"),
        prompts=("mailcraft-send_message",),
        skills=(),
    ),
    SurfaceLink(
        "mailcraft-use",
        tools=("mailcraft_save_mailbox", "mailcraft_inspect_mailbox"),
        prompts=("mailcraft-save_mailbox",),
        skills=(),
    ),
    SurfaceLink(
        "materialcraft-use",
        tools=(
            "materialcraft_graph_new",
            "materialcraft_library_list",
            "materialcraft_node_add",
        ),
        prompts=("materialcraft-build_material",),
        skills=("materialcraft", "materialcraft-product-material"),
    ),
    SurfaceLink(
        "materialcraft-use",
        tools=(
            "materialcraft_package_open",
            "materialcraft_view_render",
            "materialcraft_outputs_export",
        ),
        prompts=("materialcraft-export_material",),
        skills=(),
    ),
    SurfaceLink(
        "materialcraft-use",
        tools=(
            "materialcraft_command_list",
            "materialcraft_command_run",
            "materialcraft_command_batch",
        ),
        prompts=("materialcraft-run_commands",),
        skills=(),
    ),
    SurfaceLink(
        "pdfcraft-use",
        tools=("pdfcraft_doc_inspect", "pdfcraft_command_list", "pdfcraft_command_run"),
        prompts=("pdfcraft-edit_pdf",),
        skills=("pdfcraft", "pdfcraft-stamp-and-brand"),
    ),
    SurfaceLink(
        "pdfcraft-use",
        tools=(
            "pdfcraft_form_detect_fields",
            "pdfcraft_form_fields",
            "pdfcraft_form_fill",
        ),
        prompts=("pdfcraft-fill_form",),
        skills=(),
    ),
    SurfaceLink(
        "pdfcraft-use",
        tools=(
            "pdfcraft_redact_mark",
            "pdfcraft_redact_apply",
            "pdfcraft_doc_audit_redactions",
        ),
        prompts=("pdfcraft-redact_document",),
        skills=(),
    ),
    SurfaceLink(
        "pdfcraft-use",
        tools=(
            "pdfcraft_text_extract",
            "pdfcraft_page_extract",
            "pdfcraft_doc_export_text",
        ),
        prompts=("pdfcraft-extract_content",),
        skills=(),
    ),
    SurfaceLink(
        "pdfcraft-use",
        tools=(
            "pdfcraft_bookmark_list",
            "pdfcraft_bookmark_add",
            "pdfcraft_bookmark_set_page",
        ),
        prompts=("pdfcraft-add_bookmarks",),
        skills=(),
    ),
    SurfaceLink(
        "pdfcraft-use",
        tools=(
            "pdfcraft_ocr_status",
            "pdfcraft_ocr_recognize",
            "pdfcraft_text_extract",
        ),
        prompts=("pdfcraft-recognize_scans",),
        skills=(),
    ),
    SurfaceLink(
        "photocraft-use",
        tools=(
            "photocraft_doc_open",
            "photocraft_doc_inspect",
            "photocraft_command_list",
        ),
        prompts=("photocraft-edit_image",),
        skills=("photocraft", "photocraft-edit-product-photo"),
    ),
    SurfaceLink(
        "photocraft-use",
        tools=(
            "photocraft_doc_inspect",
            "photocraft_doc_export",
            "photocraft_doc_export_layers",
        ),
        prompts=("photocraft-export_document",),
        skills=(),
    ),
    SurfaceLink(
        "photocraft-use",
        tools=(
            "photocraft_session_list",
            "photocraft_doc_select",
            "photocraft_doc_inspect",
        ),
        prompts=("photocraft-inspect_session",),
        skills=(),
    ),
    SurfaceLink(
        "solidcraft-use",
        tools=(
            "solidcraft_new_design",
            "solidcraft_list_commands",
            "solidcraft_execute",
        ),
        prompts=("solidcraft-model_body",),
        skills=("solidcraft", "solidcraft-product-model"),
    ),
    SurfaceLink(
        "solidcraft-use",
        tools=(
            "solidcraft_set_parameter",
            "solidcraft_check_parameters",
            "solidcraft_inspect_design",
        ),
        prompts=("solidcraft-parameterize_design",),
        skills=(),
    ),
    SurfaceLink(
        "solidcraft-use",
        tools=("solidcraft_measure", "solidcraft_body_topology", "solidcraft_export"),
        prompts=("solidcraft-export_model",),
        skills=(),
    ),
    SurfaceLink(
        "soundcraft-use",
        tools=(
            "soundcraft_new_session",
            "soundcraft_inspect_session",
            "soundcraft_bounce_mix",
        ),
        prompts=("soundcraft-mix_session",),
        skills=("soundcraft", "soundcraft-promo-audio-bed"),
    ),
    SurfaceLink(
        "soundcraft-use",
        tools=("soundcraft_import_audio", "soundcraft_save_session"),
        prompts=("soundcraft-import_and_save",),
        skills=(),
    ),
    SurfaceLink(
        "soundcraft-use",
        tools=(
            "soundcraft_list_commands",
            "soundcraft_execute",
            "soundcraft_inspect_session",
        ),
        prompts=("soundcraft-edit_session",),
        skills=(),
    ),
    SurfaceLink(
        "texturecraft-use",
        tools=(
            "texturecraft_project_new",
            "texturecraft_mesh_import",
            "texturecraft_bake",
        ),
        prompts=("texturecraft-paint_mesh",),
        skills=("texturecraft", "texturecraft-texture-product"),
    ),
    SurfaceLink(
        "texturecraft-use",
        tools=(
            "texturecraft_project_open",
            "texturecraft_viewport_render",
            "texturecraft_textures_export",
        ),
        prompts=("texturecraft-export_textures",),
        skills=(),
    ),
    SurfaceLink(
        "texturecraft-use",
        tools=(
            "texturecraft_command_list",
            "texturecraft_command_run",
            "texturecraft_command_batch",
        ),
        prompts=("texturecraft-run_commands",),
        skills=(),
    ),
    SurfaceLink(
        "vectorcraft-use",
        tools=(
            "vectorcraft_inspect_document",
            "vectorcraft_draw_shape",
            "vectorcraft_draw_path",
        ),
        prompts=("vectorcraft-create_illustration",),
        skills=("vectorcraft", "vectorcraft-logo-banner"),
    ),
    SurfaceLink(
        "vectorcraft-use",
        tools=(
            "vectorcraft_select_tool",
            "vectorcraft_pathfinder",
            "vectorcraft_transform",
        ),
        prompts=("vectorcraft-edit_selection",),
        skills=(),
    ),
    SurfaceLink(
        "vectorcraft-use",
        tools=(
            "vectorcraft_inspect_document",
            "vectorcraft_export",
            "vectorcraft_render_preview",
        ),
        prompts=("vectorcraft-export_artwork",),
        skills=(),
    ),
    SurfaceLink(
        "wordcraft-use",
        tools=(
            "wordcraft_new_document",
            "wordcraft_type_text",
            "wordcraft_select_text",
        ),
        prompts=("wordcraft-write_document",),
        skills=("wordcraft", "wordcraft-press-release"),
    ),
    SurfaceLink(
        "wordcraft-use",
        tools=(
            "wordcraft_inspect_document",
            "wordcraft_list_commands",
            "wordcraft_execute",
        ),
        prompts=("wordcraft-format_document",),
        skills=(),
    ),
    SurfaceLink(
        "wordcraft-use",
        tools=(
            "wordcraft_open_document",
            "wordcraft_get_text",
            "wordcraft_save_document",
        ),
        prompts=("wordcraft-open_and_review",),
        skills=(),
    ),
    # BEGIN generated command links (scripts/generate_command_tools.py)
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
    # END generated command links (scripts/generate_command_tools.py)
)

LOCATIONS = (
    DataLocation(
        "craft-backend",
        ("Artifact",),
        "CRAFT_SUITE_API_BASE_URL",
        "craft_suite_list_media_files_handler",
        store="media library",
    ),
    DataLocation(
        "app-documents",
        ("CreativeWork", "Document"),
        "CRAFT_SUITE_READ_ROOTS",
        "anicraft_anicraft_commands",
        store="app sessions and file roots",
    ),
    DataLocation(
        "exchange-store",
        ("Artifact",),
        "SCION_EXCHANGE",
        "registry_status",
        store="exchange sinks",
    ),
)

ROLES = (
    BusinessRole(
        "brand-designer",
        tasks=("activate-app-namespace",),
        description="brand designer of the craft suite",
    ),
    BusinessRole(
        "marketing-asset-producer",
        tasks=("activate-app-namespace",),
        description="marketing asset producer of the craft suite",
    ),
    BusinessRole(
        "product-visualizer",
        tasks=("activate-app-namespace",),
        description="product visualizer of the craft suite",
    ),
    BusinessRole(
        "promo-video-editor",
        tasks=("activate-app-namespace",),
        description="promo video editor of the craft suite",
    ),
    BusinessRole(
        "sales-collateral-producer",
        tasks=("activate-app-namespace",),
        description="sales collateral producer of the craft suite",
    ),
)

UPSTREAM_TOOLS = (
    UpstreamTool(
        "anicraft",
        "anicraft_commands",
        "Lists the commands anicraft_run accepts: id, label, menu, shortcut, a summary of their params, and whether they change the document.",
        {
            "properties": {
                "filter": {
                    "description": 'Words to look for in the id or label, e.g. "tween" or "export".',
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_document",
        "The open document: stage size and frame rate, scenes, the current scene's layers and keyframes, library symbols, and the current scene, frame, layer and selection.",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_render",
        "A frame of the current scene as a PNG picture, exactly as exported.",
        {
            "properties": {
                "frame": {"minimum": 0, "type": "integer"},
                "scale": {"exclusiveMinimum": 0, "maximum": 4, "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_run",
        "Runs one command (see anicraft_commands) with its params and returns its result, plus the document revision and current frame.",
        {
            "properties": {
                "command": {
                    "description": 'Command id, e.g. "draw.rect".',
                    "type": "string",
                },
                "params": {
                    "description": 'The command\'s params, e.g. {"x": 10, "y": 10, "w": 50, "h": 50}.',
                    "type": "object",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "anicraft",
        "anicraft_run_script",
        "Runs commands in order and returns each result.",
        {
            "properties": {
                "steps": {
                    "items": {
                        "properties": {
                            "command": {"type": "string"},
                            "params": {"type": "object"},
                        },
                        "required": ["command"],
                        "type": "object",
                    },
                    "type": "array",
                }
            },
            "required": ["steps"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "command_line",
        "Type one line at the CADCraft command line, exactly as a user would at an AutoCAD-style prompt.",
        {
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "execute",
        "Run any command with JSON parameters (no prompts or dialogs).",
        {
            "properties": {"command": {"type": "string"}, "params": {"type": "object"}},
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "find_text",
        "Read the drawing's texts: TEXT, MTEXT (formatting removed), block attributes and multileaders, each with its text, insertion point `at`, height, rotation, style, layer and handle.",
        {
            "properties": {
                "contains": {"type": "string"},
                "layer": {"type": "string"},
                "limit": {"minimum": 0, "type": "integer"},
                "offset": {"minimum": 0, "type": "integer"},
                "window": {
                    "items": {
                        "items": {"type": "number"},
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array",
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "inspect_drawing",
        "Summary of the active drawing: entity counts, extents, layers, styles, blocks, layouts, selection, undo history and (optionally) entities with handles and geometry.",
        {
            "properties": {
                "entities": {"type": "boolean"},
                "limit": {"type": "integer"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "list_commands",
        "List commands with ids, labels, menu paths, aliases and parameter docs.",
        {"properties": {"filter": {"type": "string"}}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "new_drawing",
        "Create a new drawing (imperial by default, or metric).",
        {"properties": {"metric": {"type": "boolean"}}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "query_entities",
        "Entities filtered by type (Line, Circle, Polyline…), layer, current selection (selected:true; active space only) and/or a window [[x0,y0],[x1,y1]] (objects whose geometry is inside or crosses it; crossing:false = entirely inside).",
        {
            "properties": {
                "crossing": {"type": "boolean"},
                "layer": {"type": "string"},
                "limit": {"minimum": 0, "type": "integer"},
                "offset": {"minimum": 0, "type": "integer"},
                "selected": {"type": "boolean"},
                "type": {"type": "string"},
                "window": {
                    "items": {
                        "items": {"type": "number"},
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array",
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "save",
        "Save the drawing (DXF or DWG by extension).",
        {"properties": {"path": {"type": "string"}}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "script",
        "Run a multi-line script (like an AutoCAD .",
        {
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_brief_write",
        "Set the investigation brief: the question, purpose, targets, constraints and what 'done' means.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "constraints": {
                    "default": [],
                    "description": "Constraints (clean room, no running the target, time budget…).",
                    "items": {"type": "string"},
                    "type": "array",
                },
                "done_when": {
                    "default": None,
                    "description": "What a finished answer looks like.",
                    "type": ["string", "null"],
                },
                "purpose": {
                    "default": None,
                    "description": "Why the user is asking (interoperability, security review, learning…).",
                    "type": ["string", "null"],
                },
                "question": {
                    "description": "The question being answered, in one or two sentences.",
                    "type": "string",
                },
                "targets": {
                    "default": [],
                    "description": "Targets involved (paths, packages, URLs).",
                    "items": {"type": "string"},
                    "type": "array",
                },
            },
            "required": ["question"],
            "title": "BriefParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_evidence_browse",
        "View part of a stored (or inline) evidence record: the summary, one part, one row of a list, a page of a list's rows (optionally only the rows matching given field values, cut to chosen fields, with the field names listed), or a part of a function dossier (pseudocode, assembly, basic_blocks, callers, callees, flow_*…), with coverage and next_offset.",
        {
            "$defs": {
                "RecordSource": {
                    "oneOf": [
                        {
                            "additionalProperties": False,
                            "description": "Evidence already recorded in this session or project.",
                            "properties": {
                                "evidence_id": {"type": "string"},
                                "kind": {"const": "saved", "type": "string"},
                            },
                            "required": ["kind", "evidence_id"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "A full evidence record passed inline.",
                            "properties": {
                                "evidence": True,
                                "kind": {"const": "inline", "type": "string"},
                            },
                            "required": ["kind", "evidence"],
                            "type": "object",
                        },
                    ]
                },
                "Show": {
                    "oneOf": [
                        {
                            "additionalProperties": False,
                            "description": "The record without its result.",
                            "properties": {
                                "kind": {"const": "summary", "type": "string"}
                            },
                            "required": ["kind"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "One named part of the result (e.g. mitigations, linkage).",
                            "properties": {
                                "kind": {"const": "part", "type": "string"},
                                "name": {"type": "string"},
                            },
                            "required": ["kind", "name"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "One row of a list: by index, or the first whose name/address equals `pick`.",
                            "properties": {
                                "kind": {"const": "row", "type": "string"},
                                "list": {"type": "string"},
                                "pick": {"type": "string"},
                            },
                            "required": ["kind", "list", "pick"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "A page of a list (sections, symbols, functions…).",
                            "properties": {
                                "field_names": {
                                    "default": False,
                                    "description": "Also list the field names of the matching rows, to see what to match or pick.",
                                    "type": "boolean",
                                },
                                "fields": {
                                    "default": [],
                                    "description": "Return only these fields of each row (`a.b` reaches inside); a row without one leaves it out.",
                                    "items": {"type": "string"},
                                    "type": "array",
                                },
                                "kind": {"const": "rows", "type": "string"},
                                "limit": {
                                    "default": 64,
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                                "list": {"type": "string"},
                                "matching": {
                                    "additionalProperties": True,
                                    "default": {},
                                    "description": 'Keep only the rows whose fields equal these values, e.g. `{"kind": "require", "path":\n["main.js", "preload.js"]}`: every field must match, a list means any of its values,\n`a.b` reaches inside a row and null matches a field the row doesn\'t have.',
                                    "type": "object",
                                },
                                "offset": {
                                    "default": 0,
                                    "description": "Counts matching rows when `matching` is given.",
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                            },
                            "required": ["kind", "list"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "A part of a native function dossier (pseudocode, assembly, basic_blocks, callers, callees,\nincoming_references, outgoing_references, unresolved_calls, referenced_strings,\nreferenced_names, native_api, flow_summary, flow_nodes,\nflow_edges, flow_effects, flow_parameters, flow_parameter_uses,\ncomments, function). Text facets page by UTF-16 units.",
                            "properties": {
                                "kind": {"const": "function-part", "type": "string"},
                                "limit": {
                                    "default": 64,
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                                "name": {"type": "string"},
                                "offset": {
                                    "default": 0,
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                            },
                            "required": ["kind", "name"],
                            "type": "object",
                        },
                    ]
                },
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "show": {
                    "$ref": "#/$defs/Show",
                    "description": "What part of it to show.",
                },
                "source": {
                    "$ref": "#/$defs/RecordSource",
                    "description": "Where the evidence comes from.",
                },
            },
            "required": ["source", "show"],
            "title": "ShowParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_evidence_show",
        "All evidence recorded in this session (detail=summary for a compact list; filter by operation or evidence_id).",
        {
            "$defs": {"Detail": {"enum": ["complete", "summary"], "type": "string"}},
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "detail": {"$ref": "#/$defs/Detail"},
                "evidence_id": {
                    "default": None,
                    "description": "Only this record.",
                    "type": ["string", "null"],
                },
                "operation": {
                    "default": None,
                    "description": "Only records produced by this operation.",
                    "type": ["string", "null"],
                },
            },
            "title": "BundleParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_handoff_write",
        "Rewrite the handoff note: where we are, what's next, traps to avoid.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "text": {
                    "description": "Where we are, what's next, and traps to avoid. Replaces the previous handoff.",
                    "type": "string",
                }
            },
            "required": ["text"],
            "title": "HandoffParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_plan_update",
        "Replace the plan with a numbered list of steps, each todo/doing/done/blocked with a short why.",
        {
            "$defs": {
                "PlanStep": {
                    "properties": {
                        "status": {"$ref": "#/$defs/StepStatus", "default": "todo"},
                        "title": {"type": "string"},
                        "why": {"type": ["string", "null"]},
                    },
                    "required": ["title"],
                    "type": "object",
                },
                "StepStatus": {
                    "enum": ["todo", "doing", "done", "blocked"],
                    "type": "string",
                },
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "based_on_revision": {
                    "default": None,
                    "description": "The revision your change is based on (from core_investigation_show); omit to overwrite.",
                    "format": "uint64",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "steps": {
                    "description": "The whole plan, in order (replaces the previous one).",
                    "items": {"$ref": "#/$defs/PlanStep"},
                    "type": "array",
                },
            },
            "required": ["steps"],
            "title": "PlanParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_report_save",
        "Save a report a client composed (Markdown, HTML or plain text) to an absolute path the person chose.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "path": {
                    "description": "Where to save it: an absolute path ending in .md, .html, .htm or .txt.",
                    "type": "string",
                },
                "text": {"description": "The report's text.", "type": "string"},
            },
            "required": ["path", "text"],
            "title": "SaveParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_report_write",
        "Turn the investigation (brief, plan, findings, hypotheses, handoff) and the evidence ledger into a readable report: what we looked at, what we found (each finding with its plain-English summary, confidence and cited evidence), open questions, and how it was done.",
        {
            "$defs": {"ReportFormat": {"enum": ["markdown", "html"], "type": "string"}},
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "format": {
                    "$ref": "#/$defs/ReportFormat",
                    "default": "markdown",
                    "description": "markdown (default) or html. HTML is a self-contained styled page.",
                },
                "include_evidence": {
                    "default": True,
                    "description": "Include the full evidence ledger as an appendix (default true). Findings always cite ids.",
                    "type": "boolean",
                },
                "path": {
                    "default": None,
                    "description": "Absolute path to write the report to. When omitted the text is returned instead.",
                    "type": ["string", "null"],
                },
            },
            "title": "ReportParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_targets_list",
        "Every open target with its id, kind and sha256.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_unknowns_show",
        "Recorded unknowns, filtered by status, severity or domain.",
        {
            "$defs": {
                "SeverityParam": {
                    "enum": ["low", "medium", "high", "critical"],
                    "type": "string",
                },
                "UnknownStatusParam": {
                    "description": "Mirrors [`UnknownStatus`] for the schema.",
                    "enum": [
                        "open",
                        "investigating",
                        "blocked",
                        "contradicted",
                        "resolved",
                    ],
                    "type": "string",
                },
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "domain": {"default": None, "type": ["string", "null"]},
                "severity": {
                    "anyOf": [{"$ref": "#/$defs/SeverityParam"}, {"type": "null"}]
                },
                "status": {
                    "anyOf": [{"$ref": "#/$defs/UnknownStatusParam"}, {"type": "null"}]
                },
            },
            "title": "ListUnknownsParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "add_shape",
        "Insert a preset shape (rect, roundRect, ellipse, triangle, diamond, rightArrow, chevron, star5, heart, cloud, wedgeRectCallout, line, straightConnector1… see shape.",
        {
            "additionalProperties": False,
            "properties": {
                "fill": {"description": "Fill colour", "type": "string"},
                "h": {"description": "Height (pt)", "type": "number"},
                "line": {"description": "Outline colour or `none`", "type": "string"},
                "preset": {"description": "Preset name", "type": "string"},
                "text": {"description": "Text inside", "type": "string"},
                "w": {"description": "Width (pt)", "type": "number"},
                "x": {"description": "Left (pt)", "type": "number"},
                "y": {"description": "Top (pt)", "type": "number"},
            },
            "required": ["preset", "x", "y", "w", "h"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "add_slide",
        "Insert a slide after the current one with a layout (title, titleAndContent, sectionHeader, twoContent, comparison, titleOnly, blank, contentWithCaption, pictureWithCaption) and optional title/body text (body: one paragraph per line, leading tabs indent).",
        {
            "additionalProperties": False,
            "properties": {
                "body": {"description": "Body text", "type": "string"},
                "layout": {"description": "Layout name or kind", "type": "string"},
                "title": {"description": "Title text", "type": "string"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "add_text_box",
        "Insert a text box.",
        {
            "additionalProperties": False,
            "properties": {
                "align": {"description": "left|center|right|justify", "type": "string"},
                "color": {"description": "Text colour", "type": "string"},
                "h": {"description": "Height (pt)", "type": "number"},
                "size": {"description": "Font size (pt)", "type": "number"},
                "text": {
                    "description": "Text (one paragraph per line)",
                    "type": "string",
                },
                "w": {"description": "Width (pt)", "type": "number"},
                "x": {"description": "Left (pt)", "type": "number"},
                "y": {"description": "Top (pt)", "type": "number"},
            },
            "required": ["x", "y", "w", "text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "export",
        "Export slides: png/jpeg (one slide, or all with all:true), pptx, deckcraft, outline text, pdf (slides, notes pages or handouts), or an animated gif of the deck (one frame per slide).",
        {
            "additionalProperties": False,
            "properties": {
                "all": {"description": "All slides (images)", "type": "boolean"},
                "dpi": {
                    "description": "PDF: raster resolution of slide artwork, 36-600 (default 200)",
                    "type": "number",
                },
                "format": {
                    "description": "Output format (default: from the path's extension)",
                    "enum": [
                        "png",
                        "jpeg",
                        "pptx",
                        "deckcraft",
                        "outline",
                        "rtf",
                        "pdf",
                        "gif",
                    ],
                    "type": "string",
                },
                "frame": {
                    "description": "PDF notes/handouts: thin frame around each slide (default true)",
                    "type": "boolean",
                },
                "includeHidden": {
                    "description": "PDF and GIF: include hidden slides (default false)",
                    "type": "boolean",
                },
                "layout": {
                    "description": "PDF page layout (default slides)",
                    "enum": ["slides", "notes", "handouts"],
                    "type": "string",
                },
                "loop": {
                    "description": "GIF: loop forever (true, default) or play once (false)",
                    "type": "boolean",
                },
                "orientation": {
                    "description": "PDF notes/handouts: page orientation (default portrait)",
                    "enum": ["portrait", "landscape"],
                    "type": "string",
                },
                "paper": {
                    "description": "PDF notes/handouts: paper size (default letter)",
                    "enum": ["letter", "a4", "legal", "a3"],
                    "type": "string",
                },
                "path": {"description": "Output path", "type": "string"},
                "perPage": {
                    "description": "PDF handouts: slides per page (default 6)",
                    "enum": [1, 2, 3, 4, 6, 9],
                    "type": "integer",
                },
                "scale": {
                    "description": "Pixels per point for images (default 2)",
                    "type": "number",
                },
                "secondsPerSlide": {
                    "description": "GIF: seconds each slide shows (default 5)",
                    "maximum": 600,
                    "minimum": 0.1,
                    "type": "number",
                },
                "slide": {
                    "description": "Slide index for images",
                    "minimum": 0,
                    "type": "integer",
                },
                "slides": {
                    "description": "PDF and GIF: slide indices to export, in order (default all)",
                    "items": {"minimum": 0, "type": "integer"},
                    "type": "array",
                },
                "textLayer": {
                    "description": "PDF: invisible text layer for search, select and copy (default true)",
                    "type": "boolean",
                },
                "width": {
                    "description": "GIF: frame width in pixels, or a size: small 640, medium 960 (default), large 1280, extraLarge 1920; the height follows the slide's shape",
                    "oneOf": [
                        {"maximum": 3840, "minimum": 16, "type": "integer"},
                        {
                            "enum": ["small", "medium", "large", "extraLarge"],
                            "type": "string",
                        },
                    ],
                },
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "insert_chart",
        "Insert a chart (column, bar, line, pie, doughnut, area, scatter, stackedColumn…) with categories and series, optionally at a box.",
        {
            "additionalProperties": False,
            "properties": {
                "categories": {"items": {"type": "string"}, "type": "array"},
                "h": {"description": "Height", "type": "number"},
                "series": {
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "name": {"description": "Series name", "type": "string"},
                            "values": {"items": {"type": "number"}, "type": "array"},
                        },
                        "required": ["values"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "title": {"description": "Chart title", "type": "string"},
                "type": {"description": "Chart type", "type": "string"},
                "w": {"description": "Width", "type": "number"},
                "x": {"description": "Left", "type": "number"},
                "y": {"description": "Top", "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "inspect_document",
        "Slides (index, id, title, layout, shape count, transition, animations, notes), sections, theme, layouts, media and the selection.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "new_presentation",
        "Start a new presentation (one title slide).",
        {
            "additionalProperties": False,
            "properties": {
                "blank": {"description": "No first slide", "type": "boolean"},
                "theme": {"description": "Theme name", "type": "string"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "render_slide",
        "Render a slide to a PNG image and return it, to check your work visually.",
        {
            "additionalProperties": False,
            "properties": {
                "edit": {
                    "description": "Show placeholder prompts like the editor",
                    "type": "boolean",
                },
                "scale": {
                    "description": "Pixels per point (default 1 = 960×540 for 16:9)",
                    "type": "number",
                },
                "slide": {
                    "description": "Slide index (default: current)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "deckcraft",
        "save_presentation",
        "Save the active presentation (.",
        {
            "additionalProperties": False,
            "properties": {
                "path": {
                    "description": "File path (optional when it was opened from a file)",
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "batch",
        "Run several commands in order, stopping at the first error.",
        {
            "additionalProperties": False,
            "properties": {
                "commands": {
                    "description": "Commands to run in order",
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "command": {"description": "Command id", "type": "string"},
                            "params": {
                                "description": "Command parameters (see the `params` field of list_commands)",
                                "type": "object",
                            },
                        },
                        "required": ["command"],
                        "type": "object",
                    },
                    "minItems": 1,
                    "type": "array",
                },
                "script": {
                    "description": "Alternative to `commands`: lines of `command.id {json params}` (# comments allowed)",
                    "type": "string",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "execute",
        "Run any DesignCraft command by id with JSON params (ids and params from list_commands).",
        {
            "additionalProperties": False,
            "properties": {
                "command": {
                    "description": "Command id, e.g. frame.create",
                    "type": "string",
                },
                "params": {
                    "description": "Command parameters (see the `params` field of list_commands)",
                    "type": "object",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "get_story",
        "Full text of a story plus its length, frames, paragraph count, line count and overset position (length and positions are UTF-8 byte offsets, the unit text.",
        {
            "additionalProperties": False,
            "properties": {
                "frame": {
                    "description": "Text frame id",
                    "minimum": 0,
                    "type": "integer",
                },
                "story": {"description": "Story id", "minimum": 0, "type": "integer"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "inspect_document",
        "Summary of the active document: settings, pages (index, name, bounds, margins, columns), spreads with items (id, kind, bounds, fill, stroke, story), stories (id, frames, length in UTF-8 bytes, overset, preview), layers, paragraph/character styles, swatches, selection, active tool.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "designcraft",
        "list_commands",
        "List DesignCraft commands: id, label, menu path, shortcut, parameter description and whether it can run right now.",
        {
            "additionalProperties": False,
            "properties": {
                "enabledOnly": {
                    "description": "Only commands that can run right now",
                    "type": "boolean",
                },
                "filter": {
                    "description": 'Case-insensitive substring matched against id, label and menu path (e.g. "frame", "style", "Layout")',
                    "type": "string",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "new_document",
        "Create a new document and make it active.",
        {
            "additionalProperties": False,
            "properties": {
                "bleed": {
                    "anyOf": [
                        {"type": "number"},
                        {"items": {"type": "number"}, "type": "array"},
                    ],
                    "description": "Bleed on all sides (pt) or [top, bottom, inside, outside]",
                },
                "columns": {
                    "description": "Column count",
                    "minimum": 1,
                    "type": "integer",
                },
                "facingPages": {
                    "description": "Facing pages (spreads)",
                    "type": "boolean",
                },
                "gutter": {"description": "Column gutter (pt)", "type": "number"},
                "height": {"description": "Page height (pt)", "type": "number"},
                "intent": {
                    "description": "Document intent",
                    "enum": ["print", "web", "mobile"],
                    "type": "string",
                },
                "margins": {
                    "anyOf": [{"type": "number"}, {"type": "object"}],
                    "description": "Uniform margin (pt) or {top, bottom, inside, outside}",
                },
                "pages": {
                    "description": "Number of pages",
                    "minimum": 1,
                    "type": "integer",
                },
                "preset": {
                    "description": 'Page size preset, e.g. "Letter", "A4", "Tabloid"',
                    "type": "string",
                },
                "primaryTextFrame": {
                    "description": "Put a primary text frame on the parent page",
                    "type": "boolean",
                },
                "sample": {
                    "description": "Open the sample magazine instead",
                    "type": "boolean",
                },
                "slug": {
                    "anyOf": [
                        {"type": "number"},
                        {"items": {"type": "number"}, "type": "array"},
                    ],
                    "description": "Slug on all sides (pt) or [top, bottom, inside, outside]",
                },
                "startPage": {
                    "description": "Number of the first page",
                    "minimum": 1,
                    "type": "integer",
                },
                "title": {"description": "Document title", "type": "string"},
                "units": {
                    "description": 'Ruler units, e.g. "points", "picas", "millimeters"',
                    "type": "string",
                },
                "width": {"description": "Page width (pt)", "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "open_document",
        "Open a .",
        {
            "additionalProperties": False,
            "properties": {"path": {"description": "File path", "type": "string"}},
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "place_image",
        "Place an image (PNG, JPEG, WebP, GIF, TIFF) from a file `path` or `base64` data.",
        {
            "additionalProperties": False,
            "properties": {
                "base64": {
                    "description": "Image bytes, base64 (alternative to path)",
                    "type": "string",
                },
                "frame": {
                    "description": "Frame id to place into",
                    "minimum": 0,
                    "type": "integer",
                },
                "name": {"description": "Name for base64 images", "type": "string"},
                "path": {"description": "Image file path", "type": "string"},
                "spread": {
                    "description": "Spread index for a new frame (default 0)",
                    "minimum": 0,
                    "type": "integer",
                },
                "width": {
                    "description": "Width of the new frame (pt); height follows the aspect ratio",
                    "type": "number",
                },
                "x": {
                    "description": "Left of the new frame (spread pt)",
                    "type": "number",
                },
                "y": {
                    "description": "Top of the new frame (spread pt)",
                    "type": "number",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "designcraft",
        "set_story_text",
        "Replace the whole text of a story (keeps the first paragraph's and character's formatting).",
        {
            "additionalProperties": False,
            "properties": {
                "frame": {
                    "description": "Text frame id",
                    "minimum": 0,
                    "type": "integer",
                },
                "story": {"description": "Story id", "minimum": 0, "type": "integer"},
                "text": {"description": "New text", "type": "string"},
            },
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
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
    UpstreamTool(
        "figcraft",
        "batch",
        "Run several commands in order as ONE undo step (engine `command.",
        {
            "properties": {
                "commands": {
                    "description": "Steps to run",
                    "items": {
                        "properties": {
                            "as": {
                                "description": 'Name for this step, unique in the batch; later steps use its result with {"$ref": name}',
                                "type": "string",
                            },
                            "command": {"description": "Command id", "type": "string"},
                            "params": {"type": "object"},
                        },
                        "required": ["command"],
                        "type": "object",
                    },
                    "minItems": 1,
                    "type": "array",
                },
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "label": {
                    "description": 'Undo history label (default "Batch")',
                    "type": "string",
                },
                "onError": {
                    "description": "abort (default) rolls back the whole batch on the first failure; continue rolls back only the failed step, runs the rest and returns one {step, command, ok, result|error} object per step",
                    "enum": ["abort", "continue"],
                    "type": "string",
                },
            },
            "required": ["commands"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "create_node",
        "Create a layer (engine `node.",
        {
            "properties": {
                "closed": {
                    "description": "For type vector: close the path",
                    "type": "boolean",
                },
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "height": {
                    "description": "Height (default 100; ignored for lines/arrows and auto-height text)",
                    "type": "number",
                },
                "index": {
                    "description": "Z-index among the parent's children (default: on top)",
                    "minimum": 0,
                    "type": "integer",
                },
                "name": {"description": "Layer name", "type": "string"},
                "parent": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "Parent frame/group/component id (default: the current page)",
                },
                "path": {
                    "description": 'SVG path data, for type vector (e.g. "M0 0 L100 0 L50 80 Z"); its coordinates are kept relative to x/y, so a path that doesn\'t start at 0,0 is offset by its own box',
                    "type": "string",
                },
                "points": {
                    "description": "For type vector, instead of path: the points [[x, y], ...]",
                    "items": {"items": {"type": "number"}, "type": "array"},
                    "type": "array",
                },
                "props": {
                    "description": 'Any set_properties keys applied at creation, e.g. {"fill":"#3366FF","cornerRadius":12,"fontSize":24,"layout":"vertical","gap":8,"padding":16}',
                    "type": "object",
                },
                "select": {
                    "description": "Select the new layer (default true)",
                    "type": "boolean",
                },
                "text": {"description": "Characters, for type text", "type": "string"},
                "type": {
                    "description": "Layer type",
                    "enum": [
                        "frame",
                        "rectangle",
                        "ellipse",
                        "polygon",
                        "star",
                        "line",
                        "arrow",
                        "text",
                        "vector",
                        "section",
                        "component",
                        "slice",
                    ],
                    "type": "string",
                },
                "width": {
                    "description": "Width (default 100; text hugs its content unless width is set, which makes it wrap; for a vector with path, width/height scale the path, one alone keeping its proportion, and without them the path's own box is used)",
                    "type": "number",
                },
                "x": {
                    "description": "Left, relative to the parent frame (default 0). For a vector with `path` or `points`, x/y move their own origin instead: data whose box starts at (30, 0) makes a layer whose left is x + 30. Start the path at 0,0 to place its left edge at x, or set x afterwards with set_properties (which moves the left edge)",
                    "type": "number",
                },
                "y": {
                    "description": "Top, relative to the parent frame (default 0). For a vector with `path` or `points`, their own top is added, as for x",
                    "type": "number",
                },
            },
            "required": ["type"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "get_node",
        "One layer as JSON (same fields as inspect_document) with its children to `depth`.",
        {
            "properties": {
                "depth": {
                    "description": "Child depth (default 1)",
                    "minimum": 0,
                    "type": "integer",
                },
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "fields": {
                    "description": "Exact, case-sensitive top-level node keys to include at every level, pages too (e.g. name, type, x, fills, characters, pluginData). Omit for all properties; [] keeps only ids and structure. id, children, childCount and the transport's truncated marker are always kept. Selecting visible emits an explicit boolean for every node. Unknown keys are an error.",
                    "items": {
                        "enum": [
                            "absolute",
                            "absoluteBounds",
                            "annotations",
                            "arc",
                            "background",
                            "blend",
                            "board",
                            "booleanOperation",
                            "boundVariables",
                            "brush",
                            "characters",
                            "childCount",
                            "children",
                            "clip",
                            "codeLinks",
                            "componentProperties",
                            "componentPropertyDefinitions",
                            "constraints",
                            "cornerRadius",
                            "cornerSmoothing",
                            "dashes",
                            "description",
                            "devChanged",
                            "devNote",
                            "devResources",
                            "devStatus",
                            "effects",
                            "exports",
                            "fills",
                            "flows",
                            "fontFamily",
                            "fontSize",
                            "fontStyle",
                            "fontVariations",
                            "gridCell",
                            "grids",
                            "hangingList",
                            "hangingPunctuation",
                            "height",
                            "id",
                            "innerRadius",
                            "interactions",
                            "isMask",
                            "layout",
                            "leadingTrim",
                            "letterSpacing",
                            "lineHeight",
                            "lineIndentations",
                            "lineTypes",
                            "listSpacing",
                            "listStartOffsets",
                            "listStyle",
                            "locked",
                            "mainComponent",
                            "mainComponentName",
                            "maskType",
                            "maxHeight",
                            "maxLines",
                            "maxWidth",
                            "measurements",
                            "minHeight",
                            "minWidth",
                            "miterAngle",
                            "name",
                            "opacity",
                            "operandOperation",
                            "overrides",
                            "pluginData",
                            "pointCount",
                            "rotation",
                            "sectionContentsHidden",
                            "segments",
                            "sizing",
                            "slot",
                            "strokeAlign",
                            "strokeJoin",
                            "strokeSides",
                            "strokeWeight",
                            "strokes",
                            "styledRuns",
                            "styles",
                            "textAlign",
                            "textAutoResize",
                            "textDecoration",
                            "textDecorationColor",
                            "textDecorationOffset",
                            "textDecorationSkipInk",
                            "textDecorationStyle",
                            "textDecorationThickness",
                            "textPath",
                            "textStyleRanges",
                            "type",
                            "vertices",
                            "visible",
                            "width",
                            "widthProfile",
                            "x",
                            "y",
                        ],
                        "type": "string",
                    },
                    "type": "array",
                },
                "id": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "Layer id",
                },
                "maxBytes": {
                    "description": "Largest response to send, in bytes of the whole JSON-RPC message (default 8388608, which fits the usual 10 MiB client buffer); 1024 of it is kept for the envelope and the request id",
                    "minimum": 0,
                    "type": "integer",
                },
                "offset": {
                    "description": "First child to report (default 0), for reading a node with more children than fit in one message",
                    "minimum": 0,
                    "type": "integer",
                },
                "outline": {
                    "description": "Compact tree: id, name, type, characters (first 120 characters, then ... only if longer), mainComponentName and explicit visible booleans, plus structure. Cannot combine true with fields; false permits fields.",
                    "type": "boolean",
                },
            },
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "inspect_document",
        "The active document as JSON: name, path, dirty flag, current page, selection, the current page's layer tree (id, name, type, x/y relative to the parent frame (groups don't count), width, height, absoluteBounds in page coordinates, fills, strokes, effects, cornerRadius, layout, sizing, text properties, component links, overrides, bound variables), other pages summarised, styles, variable count and the undo history.",
        {
            "properties": {
                "allPages": {
                    "description": "Expand every page, not only the current one",
                    "type": "boolean",
                },
                "depth": {
                    "description": "Tree depth for the current page (default 4)",
                    "minimum": 0,
                    "type": "integer",
                },
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "fields": {
                    "description": "Exact, case-sensitive top-level node keys to include at every level, pages too (e.g. name, type, x, fills, characters, pluginData). Omit for all properties; [] keeps only ids and structure. id, children, childCount and the transport's truncated marker are always kept. Selecting visible emits an explicit boolean for every node. Unknown keys are an error.",
                    "items": {
                        "enum": [
                            "absolute",
                            "absoluteBounds",
                            "annotations",
                            "arc",
                            "background",
                            "blend",
                            "board",
                            "booleanOperation",
                            "boundVariables",
                            "brush",
                            "characters",
                            "childCount",
                            "children",
                            "clip",
                            "codeLinks",
                            "componentProperties",
                            "componentPropertyDefinitions",
                            "constraints",
                            "cornerRadius",
                            "cornerSmoothing",
                            "dashes",
                            "description",
                            "devChanged",
                            "devNote",
                            "devResources",
                            "devStatus",
                            "effects",
                            "exports",
                            "fills",
                            "flows",
                            "fontFamily",
                            "fontSize",
                            "fontStyle",
                            "fontVariations",
                            "gridCell",
                            "grids",
                            "hangingList",
                            "hangingPunctuation",
                            "height",
                            "id",
                            "innerRadius",
                            "interactions",
                            "isMask",
                            "layout",
                            "leadingTrim",
                            "letterSpacing",
                            "lineHeight",
                            "lineIndentations",
                            "lineTypes",
                            "listSpacing",
                            "listStartOffsets",
                            "listStyle",
                            "locked",
                            "mainComponent",
                            "mainComponentName",
                            "maskType",
                            "maxHeight",
                            "maxLines",
                            "maxWidth",
                            "measurements",
                            "minHeight",
                            "minWidth",
                            "miterAngle",
                            "name",
                            "opacity",
                            "operandOperation",
                            "overrides",
                            "pluginData",
                            "pointCount",
                            "rotation",
                            "sectionContentsHidden",
                            "segments",
                            "sizing",
                            "slot",
                            "strokeAlign",
                            "strokeJoin",
                            "strokeSides",
                            "strokeWeight",
                            "strokes",
                            "styledRuns",
                            "styles",
                            "textAlign",
                            "textAutoResize",
                            "textDecoration",
                            "textDecorationColor",
                            "textDecorationOffset",
                            "textDecorationSkipInk",
                            "textDecorationStyle",
                            "textDecorationThickness",
                            "textPath",
                            "textStyleRanges",
                            "type",
                            "vertices",
                            "visible",
                            "width",
                            "widthProfile",
                            "x",
                            "y",
                        ],
                        "type": "string",
                    },
                    "type": "array",
                },
                "maxBytes": {
                    "description": "Largest response to send, in bytes of the whole JSON-RPC message (default 8388608, which fits the usual 10 MiB client buffer); 1024 of it is kept for the envelope and the request id",
                    "minimum": 0,
                    "type": "integer",
                },
                "outline": {
                    "description": "Compact tree: id, name, type, characters (first 120 characters, then ... only if longer), mainComponentName and explicit visible booleans, plus structure. Cannot combine true with fields; false permits fields.",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "list_commands",
        "List FigCraft commands: id, label, menu path, shortcut, whether it is undoable, and a parameter description.",
        {
            "properties": {
                "filter": {
                    "description": "Case-insensitive substring matched against id, label, menu path and parameter docs",
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "run_command",
        "Execute one FigCraft command by id with JSON params (ids and params from list_commands).",
        {
            "properties": {
                "command": {
                    "description": "Command id, e.g. node.create, align.left, component.create, file.export",
                    "type": "string",
                },
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "params": {
                    "description": "Command parameters (see list_commands)",
                    "type": "object",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "select",
        "Replace the selection with `ids` (switching to their page).",
        {
            "properties": {
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "ids": {
                    "description": "Layer ids to select",
                    "items": {"anyOf": [{"type": "integer"}, {"type": "string"}]},
                    "type": "array",
                },
            },
            "required": ["ids"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "figcraft",
        "set_properties",
        "Set properties on one or more layers as one undo step (engine `node.",
        {
            "properties": {
                "document": {
                    "anyOf": [{"type": "integer"}, {"type": "string"}],
                    "description": "The open file to act on: its `id` (from run_command doc.list, or the `document` open_file and inspect_document return) or its path. Default: the file in front. The tab in front stays in front; with an attached app, a screenshot of the window needs the file in front",
                },
                "ids": {
                    "description": "Layer ids (default: the selection)",
                    "items": {"anyOf": [{"type": "integer"}, {"type": "string"}]},
                    "type": "array",
                },
                "props": {"description": "Property values to set", "type": "object"},
            },
            "required": ["props"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "command_list",
        "List every command (id, label, menu path, shortcut, parameter doc, enabled now).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "enabled_only": {
                    "default": None,
                    "description": "Only commands that can run right now.",
                    "type": ["boolean", "null"],
                },
                "filter": {
                    "default": None,
                    "description": "Only commands whose id or label contains this text (case-insensitive).",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "command_run",
        "Run a command by id with JSON params, e.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "id": {
                    "description": "Command id, e.g. `sequence.addEdit`, `timeline.trim`, `effects.apply`, `file.import`.",
                    "type": "string",
                },
                "params": {
                    "default": None,
                    "description": "Parameters object (see `params` in `command_list`).",
                },
            },
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "doc_inspect",
        "The project as JSON: the tree (as project_inspect) plus the active sequence (as sequence_inspect; null when there is none).",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "media_import",
        "Import media files by absolute path (MP4/MOV, WAV/MP3/FLAC/AIFF/Ogg, PNG/JPEG/…).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "bin": {
                    "default": None,
                    "description": "Bin ID to import into (optional).",
                    "format": "uint64",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "image_sequence": {
                    "default": None,
                    "description": "Import numbered stills as an image sequence (optional, default false).",
                    "type": ["boolean", "null"],
                },
                "paths": {
                    "description": "Absolute paths to media files (MP4/MOV, WAV/MP3/FLAC/AIFF/Ogg, PNG/JPEG/…).",
                    "items": {"type": "string"},
                    "type": "array",
                },
            },
            "required": ["paths"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "project_inspect",
        "Project tree (bins and items with ids, types, durations), active sequence, source clip.",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "render_frame",
        "Render the active sequence's frame (at `seconds` or the playhead) and return it as PNG.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "max_side": {
                    "default": None,
                    "description": "Longest side of the PNG (default 960).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "seconds": {
                    "default": None,
                    "description": "Timeline time in seconds (default: the playhead).",
                    "format": "double",
                    "type": ["number", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "filmcraft",
        "sequence_inspect",
        "The active sequence as JSON: settings, tracks, clips (ids, start/duration in ticks and frames, effects), transitions, markers, in/out, playhead, selection.",
        {"properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "create_table",
        "Format a range as an Excel table (structured references, banded rows, filter buttons).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "header": {
                    "description": "First row holds headers (default true)",
                    "type": "boolean",
                },
                "name": {
                    "description": "Table name (default Table1, Table2…)",
                    "type": "string",
                },
                "range": {
                    "description": 'Range including the header row, e.g. "A1:D20"',
                    "type": "string",
                },
                "style": {
                    "description": 'Table style, e.g. "TableStyleMedium2" (default), "TableStyleLight9"',
                    "type": "string",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["range"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "evaluate_formula",
        "Evaluate a formula against the active sheet WITHOUT changing any cell, e.",
        {
            "additionalProperties": False,
            "properties": {
                "cell": {
                    "description": "Evaluate as if in this cell (default: active cell)",
                    "type": "string",
                },
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "formula": {
                    "description": "Formula text, with or without the leading =",
                    "type": "string",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["formula"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "execute_command",
        "Run ANY GridCraft command by id with JSON params — every ribbon/menu action is a command.",
        {
            "additionalProperties": False,
            "properties": {
                "command": {
                    "description": 'Command id, e.g. "cell.set", "home.fillColor", "insert.chart"',
                    "type": "string",
                },
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "params": {
                    "description": "Command parameters (see the `params` field of list_commands); omit or {} for defaults",
                    "type": "object",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "list_commands",
        "List GridCraft commands: id, label, ribbon path, shortcut, a parameter description (`params`) and whether it can run right now.",
        {
            "additionalProperties": False,
            "properties": {
                "search": {
                    "description": "Case-insensitive substring matched against id, label and ribbon path",
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "list_functions",
        "List worksheet functions: name, category, signature and description.",
        {
            "additionalProperties": False,
            "properties": {
                "category": {
                    "description": 'Category, e.g. "Math & Trig", "Lookup & Reference"',
                    "type": "string",
                },
                "search": {
                    "description": "Substring of the name or description",
                    "type": "string",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "new_workbook",
        'Create a new workbook and make it active: blank, or a built-in sample ("budget", "sales", "grades").',
        {
            "additionalProperties": False,
            "properties": {
                "sample": {
                    "description": "Sample workbook",
                    "enum": ["budget", "sales", "grades"],
                    "type": "string",
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "open_workbook",
        "Open a workbook file (.",
        {
            "additionalProperties": False,
            "properties": {"path": {"description": "File path", "type": "string"}},
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "read_range",
        "Read cell values from a range as rows (2-D array).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "formatted": {
                    "description": "Return display text with number formats applied",
                    "type": "boolean",
                },
                "formulas": {
                    "description": "Return formulas instead of computed values for formula cells",
                    "type": "boolean",
                },
                "range": {
                    "description": 'A1-style range, e.g. "A1:D10", "B:B", "Sheet2!A1:C3"',
                    "type": "string",
                },
                "sheet": {
                    "description": "Sheet name (default: the active sheet)",
                    "type": "string",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "gridcraft",
        "write_range",
        "Write a 2-D array of values starting at the top-left cell of `range` (rows of cells).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Workbook id from list_windows: its most recent window (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
                "parse": {
                    "description": 'Read strings not starting with = like typed input, so "05.04.2026" becomes a date (default true); false stores them as the text they are, and "" clears the cell',
                    "type": "boolean",
                },
                "range": {
                    "description": 'Top-left cell or range, e.g. "A1" or "Sheet2!B3"',
                    "type": "string",
                },
                "values": {
                    "description": "Rows of cell values",
                    "items": {
                        "items": {"type": ["string", "number", "boolean", "null"]},
                        "type": "array",
                    },
                    "type": "array",
                },
                "window": {
                    "description": "Window id from list_windows (default: the active window)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["range", "values"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "command_batch",
        "Run several commands in order: {steps: [{id, params?",
        {
            "additionalProperties": False,
            "properties": {
                "steps": {
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "id": {"type": "string"},
                            "params": {"additionalProperties": True, "type": "object"},
                        },
                        "required": ["id"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "stop_on_error": {
                    "description": "Stop at the first failing step (default true)",
                    "type": "boolean",
                },
            },
            "required": ["steps"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "command_list",
        "Every command (engine + UI when connected) with id, label, menu, shortcut, parameter doc and whether it is enabled now.",
        {
            "additionalProperties": False,
            "properties": {
                "enabled_only": {
                    "description": "Only commands that are enabled now",
                    "type": "boolean",
                },
                "filter": {
                    "description": "Only commands whose id or label contains this text (case-insensitive)",
                    "type": "string",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "get_develop",
        "The full develop settings JSON of a photo (white balance, light, color, curves, mixer, grading, effects, crop, masks, spots…).",
        {
            "additionalProperties": False,
            "properties": {
                "id": {
                    "description": "Photo id (default: the active photo). Reads without changing the selection.",
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "import",
        "Add image/raw files to the library.",
        {
            "additionalProperties": False,
            "properties": {
                "album": {
                    "description": "Also add to this album id",
                    "type": "integer",
                },
                "destination": {
                    "description": "Copy or move: destination folder",
                    "type": "string",
                },
                "mode": {
                    "description": "add (default) = reference the files in place; copy = copy them into `destination` (default: the library's Originals/); move = as copy, then each original and its XMP sidecars are removed from the source once the copy is verified and catalogued (duplicates and failures keep their sources; `kept` lists sources left in place and why; undo leaves the moved files at the destination)",
                    "enum": ["add", "copy", "move"],
                    "type": "string",
                },
                "onDeleted": {
                    "description": "A file that is in Recently Deleted: restore (default) = bring the photo back with its edits (`restored` lists it; relinked to the file when its own is gone); skip = leave it there (the duplicate is reported with existingDeleted); fresh = delete the trashed record and import the file as a new photo",
                    "enum": ["restore", "skip", "fresh"],
                    "type": "string",
                },
                "organize": {
                    "description": "Copy or move: folders inside the destination — date (YYYY/YYYY-MM-DD, default), month (YYYY/YYYY-MM), flat, or a folder template such as {date:%Y}/{date:%Y%m%d} (→ 2026/20260114; the template's / make the levels, tokens as for rename; relative, no ..). Dated by capture time, else the import time",
                    "type": "string",
                },
                "paths": {
                    "description": "Files and/or folders",
                    "items": {"type": "string"},
                    "type": "array",
                },
                "rename": {
                    "description": "Copy or move: file-name template, e.g. {date:%Y%m%d_%H%M%S}_{seq:3} (run_command photo.renameTokens lists the tags); the extension is kept",
                    "type": "string",
                },
            },
            "required": ["paths"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "list_commands",
        "Every command (engine + UI when connected) with id, label, menu, shortcut, parameter doc and whether it is enabled now.",
        {
            "additionalProperties": False,
            "properties": {
                "filter": {
                    "description": "Only commands whose id or label contains this text (case-insensitive)",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "list_controls",
        "Every develop slider (id like `light.",
        {
            "additionalProperties": False,
            "properties": {
                "section": {
                    "description": "Only this section (e.g. light, color, effects, detail)",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "query_photos",
        "List photos (id, file name, size, rating, flag, edited…).",
        {
            "additionalProperties": False,
            "properties": {
                "filter": {
                    "additionalProperties": True,
                    "description": 'Catalog Filter JSON (e.g. {"minRating": 3})',
                    "type": "object",
                },
                "limit": {"description": "Default 200", "type": "integer"},
                "offset": {"type": "integer"},
                "sort": {"additionalProperties": True, "type": "object"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "select_photos",
        "Set the selection; the active photo (the one develop tools edit) is `active` or the first id.",
        {
            "additionalProperties": False,
            "properties": {
                "active": {"type": "integer"},
                "ids": {
                    "description": "Photo ids",
                    "items": {"type": "integer"},
                    "type": "array",
                },
                "mode": {
                    "enum": ["replace", "add", "toggle", "range"],
                    "type": "string",
                },
            },
            "required": ["ids"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "lightcraft",
        "set_develop",
        "Edit a photo (one undo step each for values and settings).",
        {
            "additionalProperties": False,
            "properties": {
                "id": {
                    "description": "Photo id (default: the active photo). Makes that photo active first.",
                    "type": "integer",
                },
                "label": {
                    "description": "History label for `settings`",
                    "type": "string",
                },
                "settings": {
                    "additionalProperties": True,
                    "description": "Partial DevelopSettings JSON to merge",
                    "type": "object",
                },
                "values": {
                    "additionalProperties": {"type": "number"},
                    "description": "controlId → value",
                    "type": "object",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "inspect_mailbox",
        "Accounts and how much of everything the mailbox holds.",
        {"properties": {}, "required": [], "type": "object"},
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "list_contacts",
        "People of every account, unless `account` names one, optionally filtered by name, company or address.",
        {
            "properties": {
                "account": {
                    "description": "all, here (this computer) or an account's id"
                },
                "query": {"description": "Filter", "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "list_folders",
        "Every account's folder tree with message and unread counts.",
        {"properties": {}, "required": [], "type": "object"},
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "list_messages",
        "The message list of a folder, newest first, optionally narrowed by a search (from:, subject:, has:attachment, is:unread, before:/after:YYYY-MM-DD…).",
        {
            "properties": {
                "account": {
                    "description": "Whose folder `folder` means, and only with it: an account that is there, and the folder has to be that account's. Without it, a kind is of the account in view, and a path is looked for there before any other account. list_folders says each account's id",
                    "type": "number",
                },
                "folder": {
                    "description": "Folder id, kind (inbox, sent, drafts, deleted, junk, archive, outbox) or path (default: the folder in view)",
                    "type": "string",
                },
                "limit": {
                    "description": "Most messages to return (default 50)",
                    "type": "number",
                },
                "query": {"description": "Search", "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "open_mailbox",
        "Open a .",
        {
            "properties": {
                "path": {"description": "Mailbox file path", "type": "string"},
                "sample": {"type": "boolean"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "read_message",
        "One message in full: sender and recipients, body text, attachments, and `authentication` (spf, dkim, dkimDomain, dmarc: what the account's own mail server wrote in its topmost Authentication-Results; absent when it wrote none; dkimDomain is the signer's choice, so it comes framed).",
        {
            "properties": {"id": {"description": "Message id", "type": "number"}},
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "save_mailbox",
        "Save the mailbox to a .",
        {
            "properties": {
                "path": {
                    "description": "File path; omit to save in place",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "send_message",
        "Write and send a new message.",
        {
            "properties": {
                "bcc": {"description": "Bcc", "type": "string"},
                "body": {"description": "Text", "type": "string"},
                "cc": {"description": "Cc", "type": "string"},
                "confirmed": {"type": "boolean"},
                "moveToBcc": {"type": "boolean"},
                "subject": {"description": "Subject", "type": "string"},
                "to": {"description": "Recipients, separated by ;", "type": "string"},
            },
            "required": ["to", "subject", "body"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "status",
        "Whether the mailbox is open.",
        {"properties": {}, "required": [], "type": "object"},
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "command_batch",
        "Run several commands in order: steps [{id, params}].",
        {
            "$defs": {
                "RunParams": {
                    "properties": {
                        "id": {
                            "description": "Command id from `command_list`, e.g. `graph.node.add`, `graph.connect`, `edit.undo`.",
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
        "materialcraft",
        "command_list",
        "List engine commands: id, label, menu path, shortcut, params doc and whether it can run now.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "filter": {
                    "description": "Only entries whose id or label contains this text (case-insensitive).",
                    "type": ["string", "null"],
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "command_run",
        "Run an engine command by id with JSON params (see command_list).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "id": {
                    "description": "Command id from `command_list`, e.g. `graph.node.add`, `graph.connect`, `edit.undo`.",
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
        "materialcraft",
        "graph_new",
        "Add a new graph to the package from a template and open it.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "name": {"type": ["string", "null"]},
                "size": {
                    "description": "Graph size in pixels, a power of two from 16 to 8192 (default 1024).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "template": {
                    "description": "Template id: empty, pbr (default: six material outputs), bricks, stone_tiles, wood, metal_plates, rusty_metal, lava, marble, wicker, fabric, ground.",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "library_list",
        "The node library: every node's id, label, category, input and output ports and parameters (id, default, range, enum options).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "category": {
                    "description": 'Only nodes in this library category, e.g. "Noises", "Patterns", "Filters/Blurs".',
                    "type": ["string", "null"],
                },
                "filter": {
                    "description": "Only nodes whose id or label contains this text.",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "node_add",
        "Add a node to the open graph (optionally wired from another node's output).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "at": {
                    "description": "Graph position `[x, y]` (default: right of `connectFrom`, else the origin).",
                    "items": {"format": "float", "type": "number"},
                    "maxItems": 2,
                    "minItems": 2,
                    "type": ["array", "null"],
                },
                "connectFrom": {
                    "description": "Wire `{node, port?}`'s output into the new node's first input."
                },
                "def": {
                    "description": "Node definition id from `library_list`, e.g. `perlin_noise`, `blend`, `levels`, `normal`, `output`.",
                    "type": "string",
                },
                "params": {
                    "description": 'Parameter values by id (see `library_list`): numbers, `[x, y]`, `"#rrggbb"`, enum indices.'
                },
            },
            "required": ["def"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "outputs_export",
        "Cook a graph at full size and write every output (base color, normal, roughness, …) into a folder relative to the write root.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "depth": {
                    "description": "8, 16 or 32 bits (default: the graph's output format).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "dir": {
                    "description": "Output folder relative to the write root (created if missing; `.` = the root).",
                    "type": "string",
                },
                "format": {
                    "description": "png (default), jpg, tga, tif, bmp, webp, exr, hdr.",
                    "type": ["string", "null"],
                },
                "graph": {
                    "description": "Graph index (default: the open graph).",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "pattern": {
                    "description": "File name pattern with $(graph), $(identifier) and $(usage) (default `$(graph)_$(identifier)`).",
                    "type": ["string", "null"],
                },
            },
            "required": ["dir"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "package_open",
        "Open an .",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "path": {
                    "description": "Forward-slash path relative to the workspace root.",
                    "type": "string",
                }
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "materialcraft",
        "view_render",
        "Headless: render the material on the 3D view's scene, or a node's output (view 2d), as a PNG up to 2048 px a side.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "properties": {
                "displacement": {
                    "description": "With `hq`: displacement depth in scene radii (default 0.04).",
                    "format": "float",
                    "type": ["number", "null"],
                },
                "full": {
                    "description": "Cook at the full graph size instead of the preview size.",
                    "type": ["boolean", "null"],
                },
                "height": {
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "hq": {
                    "description": "3D beauty render: real displacement from the height output, ambient occlusion and a\nshadowed key light (slower).",
                    "type": ["boolean", "null"],
                },
                "node": {
                    "description": "2D: the node to show (default: the 2D view's node, else the first output).",
                    "format": "uint64",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "pitch": {"format": "float", "type": ["number", "null"]},
                "port": {
                    "description": "2D: the output port index.",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "scene": {
                    "description": "3D scene: rounded_cube, cube, sphere, cylinder, plane, torus, material_ball.",
                    "type": ["string", "null"],
                },
                "tiling": {
                    "description": "3D: UV repeats of the material on the scene for this render only.",
                    "format": "float",
                    "type": ["number", "null"],
                },
                "view": {
                    "description": "`3d` (default: the material on the 3D view's scene) or `2d` (a node's output).",
                    "type": ["string", "null"],
                },
                "width": {
                    "description": "Pixels, 16..2048.",
                    "format": "uint32",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "yaw": {
                    "description": "Camera yaw/pitch in degrees for this render only.",
                    "format": "float",
                    "type": ["number", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "bookmark_add",
        "Add a bookmark that goes to a page, under a parent bookmark (or at the top level), at a position.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "left": {
                    "description": "Points from the left of the displayed page.",
                    "maximum": 1000000,
                    "minimum": -1000000,
                    "type": "number",
                },
                "page": {"minimum": 1, "type": "integer"},
                "parent": {
                    "description": "Parent bookmark (omit for the top level): 1-based positions from the top level, e.g. [2, 1] = the first child of the second bookmark.",
                    "items": {"minimum": 1, "type": "integer"},
                    "type": "array",
                },
                "position": {
                    "description": "1-based position among the parent's children (default: last).",
                    "minimum": 1,
                    "type": "integer",
                },
                "title": {"minLength": 1, "type": "string"},
                "top": {
                    "description": "Points from the top of the displayed page.",
                    "maximum": 1000000,
                    "minimum": -1000000,
                    "type": "number",
                },
            },
            "required": ["doc", "title", "page"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "bookmark_list",
        "The bookmarks in outline order, one page at a time: each with its path (1-based, as the other bookmark tools take it), title, target page and open state, its colour ([r, g, b], 0-1) and bold or italic style when it has them, and its children on the same page.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "limit": {
                    "description": "Bookmarks in the page (default 100)",
                    "maximum": 1000,
                    "minimum": 1,
                    "type": "integer",
                },
                "offset": {
                    "description": "Where the page starts, counted from 0 (the previous page's next)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "bookmark_set_page",
        "Point a bookmark at another page.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "page": {"minimum": 1, "type": "integer"},
                "path": {
                    "description": "The bookmark: 1-based positions from the top level, e.g. [2, 1] = the first child of the second bookmark.",
                    "items": {"minimum": 1, "type": "integer"},
                    "type": "array",
                },
            },
            "required": ["doc", "path", "page"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "command_list",
        "Every registered PdfCraft command with its menu, shortcut, whether it is enabled now, and the tool that automates it.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "enabled_only": {"type": "boolean"},
                "filter": {"type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "command_run",
        "Run a registry command through its headless tool.",
        {
            "additionalProperties": False,
            "properties": {"id": {"type": "string"}, "params": {"type": "object"}},
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "doc_audit_redactions",
        "Find faux redactions: opaque filled rectangles painted over text that is still extractable, and /Redact annotations that were marked but never applied.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                }
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "doc_export_text",
        "Write the reading-order text of pages to a .",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to export (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "path": {"type": "string"},
            },
            "required": ["doc", "path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "doc_inspect",
        "With doc, return doc_info; otherwise return information for every open document (empty documents array when none are open).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "form_detect_fields",
        "Prepare a form ▸ automatic field detection: find the blanks a printed form asks to be filled (underscore runs, lines, empty boxes, rows of comb boxes, small squares for check boxes; on scanned pages read from the pixels) and name each field from its label.",
        {
            "additionalProperties": False,
            "properties": {
                "add": {"type": "boolean"},
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to look at (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "form_fields",
        "Every interactive form field: name, type (text, checkbox, radio, combo, list, button, signature), value, options, page, rect (top-left-origin points) and rotation (0, 90, 180 or 270 degrees counterclockwise), read-only and required flags.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                }
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "form_fill",
        "Set several fields at once (one undo step).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "values": {"description": "Field name → value.", "type": "object"},
            },
            "required": ["doc", "values"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "ocr_recognize",
        "Scan & OCR ▸ Recognize text: render pages, read the words in them and add them as invisible text over the page image, so scanned pages become searchable and selectable (a searchable image; the image is not changed).",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "dpi": {
                    "description": "Resolution pages are read at (default 300; a scanned page is read at most at its own resolution).",
                    "maximum": 600,
                    "minimum": 72,
                    "type": "number",
                },
                "language": {
                    "description": "Document language (default en).",
                    "enum": ["en"],
                    "type": "string",
                },
                "pages": {
                    "description": "1-based page numbers to recognise (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "skip_text_pages": {
                    "description": "Leave pages that already contain text alone (default true). false also reads pictures on such pages, without adding their text again.",
                    "type": "boolean",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "ocr_status",
        "Whether text recognition is available (its models are installed: release packages include them; a source build fetches them with `cargo xtask models`; PDFCRAFT_MODELS overrides), where it looks for them, and the languages it reads.",
        {
            "additionalProperties": False,
            "properties": {},
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "page_extract",
        "Copy pages into a new PDF (links, bookmarks, fields and layers that belong to them come along).",
        {
            "additionalProperties": False,
            "properties": {
                "delete": {"type": "boolean"},
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "open": {
                    "description": "Also open the result as a new document (default: only when out is omitted).",
                    "type": "boolean",
                },
                "out": {
                    "description": "File to write. Omit to open the result as a new unsaved document instead.",
                    "type": "string",
                },
                "out_dir": {"type": "string"},
                "pages": {
                    "description": "1-based page numbers to extract.",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "separate": {"type": "boolean"},
            },
            "required": ["doc", "pages"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "redact_apply",
        "Apply the redaction marks (all, or those on pages): text, images, vectors, comments and form fields under them are removed for good and boxes are drawn in their place.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers whose marks to apply (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "redact_mark",
        "Mark content for redaction (nothing is removed until redact_apply).",
        {
            "additionalProperties": False,
            "properties": {
                "author": {"type": "string"},
                "case_sensitive": {
                    "description": "Match letter case for find or words (default false).",
                    "type": "boolean",
                },
                "code_set": {"enum": ["foia", "privacy-act"], "type": "string"},
                "codes": {
                    "description": 'Redaction codes from code_set, e.g. ["(b)(6)"].',
                    "items": {"type": "string"},
                    "minItems": 1,
                    "type": "array",
                },
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "fill": {"description": "#RRGGBB or a colour name.", "type": "string"},
                "find": {"minLength": 1, "type": "string"},
                "overlay": {"type": "string"},
                "page": {
                    "description": "Single page to mark; mutually exclusive with pages.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to search or mark (default: all); mutually exclusive with page, and not valid with rect.",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "pattern": {
                    "enum": ["phone", "email", "credit-card", "ssn", "date"],
                    "type": "string",
                },
                "rect": {
                    "items": {"type": "number"},
                    "maxItems": 4,
                    "minItems": 4,
                    "type": "array",
                },
                "whole_pages": {"type": "boolean"},
                "whole_words": {
                    "description": "Match whole words for find or words (default false).",
                    "type": "boolean",
                },
                "words": {
                    "items": {"minLength": 1, "type": "string"},
                    "maxItems": 1000,
                    "minItems": 1,
                    "type": "array",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "pdfcraft",
        "text_extract",
        "Extract the text of some or all pages, in reading order.",
        {
            "additionalProperties": False,
            "properties": {
                "doc": {
                    "description": "Document id from doc_open or doc_list.",
                    "minimum": 1,
                    "type": "integer",
                },
                "pages": {
                    "description": "1-based page numbers to extract (default: all).",
                    "items": {"minimum": 1, "type": "integer"},
                    "minItems": 1,
                    "type": "array",
                },
                "rect": {
                    "description": "Column select: [x0, y0, x1, y1] in points from the top-left of the displayed page; a glyph counts when its centre is inside.",
                    "items": {"type": "number"},
                    "maxItems": 4,
                    "minItems": 4,
                    "type": "array",
                },
            },
            "required": ["doc"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "command_list",
        "List engine commands.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "enabled_only": {
                    "default": None,
                    "description": "Only commands that can run right now.",
                    "type": ["boolean", "null"],
                },
                "filter": {
                    "default": None,
                    "description": "Only commands whose id, label or keywords contain this text (case-insensitive).",
                    "type": ["string", "null"],
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_export",
        "Export the document to another format (same as doc_save with an explicit path/format).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "ddsCompression": {
                    "default": None,
                    "description": 'DDS: "none" (uncompressed, the default), "bc1" (DXT1: alpha on or off), "bc2" (DXT3) or\n"bc3" (DXT5).',
                    "type": ["string", "null"],
                },
                "ddsMipmaps": {
                    "default": False,
                    "description": "DDS: also write the full mip chain, each level a box filter of the one above.",
                    "type": "boolean",
                },
                "dpxBits": {
                    "default": None,
                    "description": "DPX: 8, 10, 12 or 16 bits per sample. Unset: 8 for an 8-bit document, else 16.",
                    "format": "uint8",
                    "maximum": 255,
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "format": {
                    "default": None,
                    "description": "Format override as an extension (pcraft, psd, png, jpg, tif, webp, exr, …).",
                    "type": ["string", "null"],
                },
                "index": {
                    "default": None,
                    "format": "uint",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "path": {
                    "default": None,
                    "description": "Target beneath the configured automation write root: relative (forward slashes) or absolute.\nThe extension selects the format. Omit to write back to the document's own file, which\nworks only for a PSD, PSB or .pcraft file kept in its own format; any other save needs\n`path`, so a flattened or converted copy never replaces the opened file.",
                    "type": ["string", "null"],
                },
                "quality": {
                    "default": None,
                    "description": "JPEG or WebP quality 1..100. A WebP saved with a quality is lossy; without one it is lossless.",
                    "format": "uint8",
                    "maximum": 255,
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "tgaBits": {
                    "default": None,
                    "description": "TGA: 24 or 32 bits per pixel. 32 writes the alpha channel (or else the transparency) as the\nalpha, 24 none. Unset: 32 with an alpha channel or transparency, else 24.",
                    "format": "uint8",
                    "maximum": 255,
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "tiffLayers": {
                    "default": False,
                    "description": "TIFF: keep the layers (Photoshop layer data). Off by default: a flat TIFF.",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_export_layers",
        "Export top-level layers as files (groups merged).",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "dir": {
                    "description": "Directory beneath the configured automation write root: relative (forward slashes) or absolute.",
                    "type": "string",
                },
                "format": {
                    "default": None,
                    "description": "Export format (default png).",
                    "type": ["string", "null"],
                },
                "index": {
                    "default": None,
                    "description": "Document index from `session_list` (default: the active document).",
                    "format": "uint",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "prefix": {
                    "default": None,
                    "description": "Filename prefix (default: the document name).",
                    "type": ["string", "null"],
                },
                "quality": {
                    "default": None,
                    "description": "Encoder quality, 0..12, for the formats that take one.",
                    "format": "double",
                    "type": ["number", "null"],
                },
                "visible_only": {
                    "default": None,
                    "description": "Export only the layers that are visible (default true).",
                    "type": ["boolean", "null"],
                },
            },
            "required": ["dir"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_inspect",
        "Document state as JSON: layer tree (top to bottom), history, selection, active layer.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "index": {
                    "default": None,
                    "description": "Document index from `session_list` (default: the active document).",
                    "format": "uint",
                    "minimum": 0,
                    "type": ["integer", "null"],
                }
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_open",
        "Open an image or document file and make it active.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "path": {
                    "description": "Path beneath the configured automation read root: relative (forward slashes) or absolute.",
                    "type": "string",
                }
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "doc_select",
        "Make the document at `index` active.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "index": {"format": "uint", "minimum": 0, "type": "integer"}
            },
            "required": ["index"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "photocraft",
        "session_list",
        "List open documents (index, name, size, dirty) and the active index.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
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
    UpstreamTool(
        "soundcraft",
        "bounce_mix",
        "Render the mix to an audio file.",
        {
            "properties": {
                "bit_depth": {"type": "string"},
                "end": {},
                "format": {
                    "enum": ["wav", "wave", "bwf", "aif", "aiff", "flac"],
                    "type": "string",
                },
                "normalize": {"type": "boolean"},
                "path": {"type": "string"},
                "start": {},
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "execute",
        "Run one command by id with JSON params.",
        {
            "properties": {"command": {"type": "string"}, "params": {"type": "object"}},
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "import_audio",
        "Import an audio file (WAV, AIFF, FLAC, MP3, OGG, AAC/M4A, ALAC, CAF) onto a new or existing track.",
        {
            "properties": {
                "at": {},
                "path": {"type": "string"},
                "track": {"type": ["string", "integer"]},
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "inspect_session",
        "The whole session as JSON: tracks (clips, inserts, sends, automation), busses, markers, groups, selection, transport.",
        {
            "properties": {"detail": {"enum": ["summary", "full"], "type": "string"}},
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "list_commands",
        "List SoundCraft commands (id, label, menu path, shortcut, params doc, enabled).",
        {
            "properties": {
                "filter": {"description": "substring of id or label", "type": "string"}
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "new_session",
        "Start a new session (optionally the built-in demo).",
        {
            "properties": {
                "name": {"type": "string"},
                "sample_rate": {"type": "integer"},
                "template": {"enum": ["blank", "demo"], "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "soundcraft",
        "save_session",
        "Save the session (path required the first time; replace: true to save over another existing file).",
        {
            "properties": {"path": {"type": "string"}, "replace": {"type": "boolean"}},
            "required": [],
            "type": "object",
        },
        False,
    ),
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
    UpstreamTool(
        "vectorcraft",
        "draw_path",
        "Create a path from points ([[x,y],…] or [{x,y,in?",
        {
            "additionalProperties": False,
            "properties": {
                "cap": {
                    "description": "Stroke cap",
                    "enum": ["butt", "round", "square", "projecting"],
                    "type": "string",
                },
                "closed": {
                    "description": "Close the path (points only)",
                    "type": "boolean",
                },
                "d": {
                    "description": 'SVG path data (alternative to points), e.g. "M0 0 L100 0 L50 80 Z"',
                    "type": "string",
                },
                "dash": {
                    "anyOf": [
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "description": "Dash and gap lengths in pt ([d, g, …]), or null for a solid stroke (stroke.set `dash`)",
                },
                "effects": {
                    "description": "Live effects applied in order, as apply_effect: [{effect: id (effect.list), params?: {…}}]",
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "effect": {
                                "description": 'Effect id, e.g. "blur.gaussian"',
                                "type": "string",
                            },
                            "params": {"type": "object"},
                        },
                        "required": ["effect"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "fill": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Fill: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "join": {
                    "description": "Stroke corner join",
                    "enum": ["miter", "round", "bevel"],
                    "type": "string",
                },
                "name": {"description": "Name in the Layers panel", "type": "string"},
                "opacity": {
                    "description": "Opacity in % (object.setProps `opacity`); doc_inspect reads it back as `opacityPct` (its `opacity` is a 0–1 fraction)",
                    "maximum": 100,
                    "minimum": 0,
                    "type": "number",
                },
                "points": {
                    "description": "Anchors: [x,y] pairs or {x, y, in?, out?, smooth?} objects",
                    "items": {
                        "anyOf": [
                            {
                                "items": {"type": "number"},
                                "minItems": 2,
                                "type": "array",
                            },
                            {"type": "object"},
                        ]
                    },
                    "type": "array",
                },
                "stroke": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Stroke: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "strokeWidth": {"description": "Stroke weight in pt", "type": "number"},
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "draw_shape",
        "Create a live shape and apply optional paint.",
        {
            "additionalProperties": False,
            "properties": {
                "cap": {
                    "description": "Stroke cap",
                    "enum": ["butt", "round", "square", "projecting"],
                    "type": "string",
                },
                "cx": {"description": "Centre x (polygon/star)", "type": "number"},
                "cy": {"description": "Centre y (polygon/star)", "type": "number"},
                "dash": {
                    "anyOf": [
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "description": "Dash and gap lengths in pt ([d, g, …]), or null for a solid stroke (stroke.set `dash`)",
                },
                "effects": {
                    "description": "Live effects applied in order, as apply_effect: [{effect: id (effect.list), params?: {…}}]",
                    "items": {
                        "additionalProperties": False,
                        "properties": {
                            "effect": {
                                "description": 'Effect id, e.g. "blur.gaussian"',
                                "type": "string",
                            },
                            "params": {"type": "object"},
                        },
                        "required": ["effect"],
                        "type": "object",
                    },
                    "type": "array",
                },
                "fill": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Fill: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "height": {
                    "description": "Height (rectangle/ellipse)",
                    "type": "number",
                },
                "join": {
                    "description": "Stroke corner join",
                    "enum": ["miter", "round", "bevel"],
                    "type": "string",
                },
                "name": {"description": "Name in the Layers panel", "type": "string"},
                "opacity": {
                    "description": "Opacity in % (object.setProps `opacity`); doc_inspect reads it back as `opacityPct` (its `opacity` is a 0–1 fraction)",
                    "maximum": 100,
                    "minimum": 0,
                    "type": "number",
                },
                "points": {
                    "description": "Star points (default 5)",
                    "minimum": 3,
                    "type": "integer",
                },
                "radius": {
                    "description": "Corner radius (rectangle) or radius (polygon)",
                    "type": "number",
                },
                "radius1": {"description": "Star outer radius", "type": "number"},
                "radius2": {"description": "Star inner radius", "type": "number"},
                "rotation": {
                    "description": "Rotation in degrees (polygon/star)",
                    "type": "number",
                },
                "shape": {
                    "enum": ["rectangle", "ellipse", "polygon", "star", "line"],
                    "type": "string",
                },
                "sides": {
                    "description": "Polygon sides (default 6)",
                    "minimum": 3,
                    "type": "integer",
                },
                "stroke": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "object"},
                    ],
                    "description": 'Stroke: "#rrggbb", "none", [r,g,b] (0..1), {"c","m","y","k"}, {"gray"}, or a full paint.setFill params object ({"gradient":…} / {"swatch":name})',
                },
                "strokeWidth": {"description": "Stroke weight in pt", "type": "number"},
                "width": {"description": "Width (rectangle/ellipse)", "type": "number"},
                "x": {"description": "Left (rectangle/ellipse)", "type": "number"},
                "x1": {"description": "Line start x", "type": "number"},
                "x2": {"description": "Line end x", "type": "number"},
                "y": {"description": "Top (rectangle/ellipse)", "type": "number"},
                "y1": {"description": "Line start y", "type": "number"},
                "y2": {"description": "Line end y", "type": "number"},
            },
            "required": ["shape"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "export",
        "Export the active document with the engine's document.",
        {
            "additionalProperties": False,
            "properties": {
                "artboard": {
                    "description": "0-based artboard (default: the first; PDF and .ai default: all)",
                    "minimum": 0,
                    "type": "integer",
                },
                "format": {
                    "description": "Default: from the path's extension",
                    "enum": [
                        "vectorcraft",
                        "svg",
                        "svgz",
                        "pdf",
                        "ai",
                        "png",
                        "jpg",
                        "gif",
                        "webp",
                        "tiff",
                        "bmp",
                        "template",
                        "png8",
                        "txt",
                        "dxf",
                        "eps",
                        "emf",
                        "wmf",
                        "tga",
                        "psd",
                    ],
                    "type": "string",
                },
                "options": {
                    "description": 'More format options, passed through (see run_command document.formats), e.g. {"quality": 80} for jpg or {"advanced": {"outlineText": true}} for PDF text as outlines (default false: live text)',
                    "type": "object",
                },
                "outlineText": {
                    "description": "SVG/SVGZ: true writes text as outlines (viewable without the fonts). DXF takes it too (type outlined anyway unless preserve: editability). PDF uses options.advanced.outlineText instead (default false: live text)",
                    "type": "boolean",
                },
                "path": {
                    "description": "Destination file (omit to get dataBase64)",
                    "type": "string",
                },
                "range": {
                    "description": '1-based artboards such as "1-3, 5" (PDF and .ai: one page each; SVG and SVGZ: one file each; EPS: one file each, after a central file of the whole document when there are two or more and art shows; rasters, DXF, EMF and WMF: one, or one file each with options.useArtboards: true)',
                    "type": "string",
                },
                "scale": {
                    "description": "Raster pixels per point (default 1)",
                    "type": "number",
                },
                "selection": {
                    "description": "Export only the selection, cropped to it",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "inspect_document",
        "Summary of the active document: artboards, layer tree (ids, names, kinds, bounds, fill/stroke; `opacity` as a 0–1 fraction and `opacityPct` in the 0–100 % scale the drawing tools take), selection, undo history, current tool and default paint.",
        {
            "additionalProperties": False,
            "properties": {
                "childLimit": {
                    "description": "Children shown per node (default all; a level that shows fewer reports childCount)",
                    "minimum": 0,
                    "type": "integer",
                },
                "depth": {
                    "description": "Child levels of the layer tree to include (default all; 0 = top layers with counts)",
                    "minimum": 0,
                    "type": "integer",
                },
                "ids": {
                    "description": "List just these nodes (any level) as `nodes` instead of the whole layer tree; an unknown id is an error",
                    "items": {"minimum": 0, "type": "integer"},
                    "maxItems": 10000,
                    "type": "array",
                },
                "kind": {
                    "description": "List every node of this panel label (Layer, Group, Path, Type, Image, ...; ignores case) as `nodes`, each with its ancestor `path`; searches the subtrees of `ids` when given",
                    "type": "string",
                },
                "limit": {
                    "description": "At most this many layers or nodes (the reply adds `total`)",
                    "minimum": 0,
                    "type": "integer",
                },
                "offset": {
                    "description": "Layers or nodes skipped first (default 0)",
                    "minimum": 0,
                    "type": "integer",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "pathfinder",
        "Combine the selected (or `ids`) objects destructively, back to front: unite, minusFront, intersect, exclude, divide, trim, merge, crop, outline, minusBack.",
        {
            "additionalProperties": False,
            "properties": {
                "ids": {"items": {"type": "integer"}, "type": "array"},
                "operation": {
                    "enum": [
                        "unite",
                        "minusFront",
                        "intersect",
                        "exclude",
                        "divide",
                        "trim",
                        "merge",
                        "crop",
                        "outline",
                        "minusBack",
                    ],
                    "type": "string",
                },
            },
            "required": ["operation"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "render_preview",
        "Render an artboard (default the first) as inline PNG without changing the document.",
        {
            "additionalProperties": False,
            "properties": {
                "artboard": {
                    "description": "0-based artboard (default 0)",
                    "minimum": 0,
                    "type": "integer",
                },
                "max_side": {"maximum": 4096, "minimum": 1, "type": "integer"},
                "traceViews": {
                    "description": "Draw Image Trace objects in the view set with imageTrace.setView (outlines, the source image…), as the app's window does; by default they draw their tracing result, as exports do",
                    "type": "boolean",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "select_tool",
        "Switch the active tool (as clicking it in the Tools panel).",
        {
            "additionalProperties": False,
            "properties": {"tool": {"description": "Tool id", "type": "string"}},
            "required": ["tool"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "vectorcraft",
        "transform",
        "Move, rotate, scale, reflect or shear the selection (or `ids`); several may be combined and run in that order.",
        {
            "additionalProperties": False,
            "properties": {
                "copy": {"type": "boolean"},
                "dx": {"description": "Move right", "type": "number"},
                "dy": {"description": "Move down", "type": "number"},
                "ids": {"items": {"type": "integer"}, "type": "array"},
                "origin": {
                    "items": {"type": "number"},
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array",
                },
                "reflect": {"enum": ["vertical", "horizontal"], "type": "string"},
                "rotate": {"description": "Rotation in degrees", "type": "number"},
                "scale": {"description": "Uniform scale in %", "type": "number"},
                "scaleX": {"description": "Horizontal scale in %", "type": "number"},
                "scaleY": {"description": "Vertical scale in %", "type": "number"},
                "shear": {
                    "description": "Shear angle in degrees (horizontal axis)",
                    "type": "number",
                },
            },
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "execute",
        "Run one command by id with params, e.",
        {
            "properties": {
                "command": {"description": "Command id", "type": "string"},
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "params": {"description": "Command parameters", "type": "object"},
            },
            "required": ["command"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "get_text",
        "Body text with tracked deletions omitted.",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "inspect_document",
        "Structure: blocks with text, styles, formatting runs, lists, tables, sections, parts, selection, pages.",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "list_commands",
        "Every WordCraft command: id, label, ribbon location, shortcut and params.",
        {
            "properties": {
                "query": {
                    "description": "Case-insensitive filter on id/label/location",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "new_document",
        "Start a document: blank, sample, letter, resume or report.",
        {
            "properties": {
                "template": {
                    "description": "blank|sample|letter|resume|report",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "open_document",
        "Open a .",
        {
            "properties": {
                "password": {
                    "description": "Password, if the file is protected",
                    "type": "string",
                },
                "path": {"description": "File path", "type": "string"},
            },
            "required": ["path"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "save_document",
        "Save (format from the extension: docx, pdf, odt, rtf, html, md, tex, txt, png).",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "path": {
                    "description": "File path; omit to save in place",
                    "type": "string",
                },
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "select_text",
        "Select the n-th occurrence of some text.",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "occurrence": {"description": "1-based", "type": "number"},
                "text": {"description": "Text to find", "type": "string"},
            },
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "wordcraft",
        "type_text",
        "Type at the caret (replacing the selection).",
        {
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active.",
                    "minimum": 0,
                    "type": "integer",
                },
                "paragraphs": {"type": "boolean"},
                "text": {"description": "Text", "type": "string"},
            },
            "required": ["text"],
            "type": "object",
        },
        False,
    ),
    # BEGIN generated command upstream tools (scripts/generate_command_tools.py)
    UpstreamTool(
        "anicraft",
        "cmd_doc_set_stage",
        'anicraft: Document Settings (command `doc.set_stage`). Params: {width?, height?, fps?, background?: "#rrggbb"} Menu: Modify.',
        {
            "additionalProperties": True,
            "properties": {"background": {}, "fps": {}, "height": {}, "width": {}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "anicraft",
        "cmd_draw_ellipse",
        "anicraft: Oval (command `draw.ellipse`). Params: {x, y, w, h, fill?, stroke?, stroke_width?, profile?, cap?, join?, style?, dash?, object?}",
        {
            "additionalProperties": True,
            "properties": {
                "cap": {},
                "dash": {},
                "fill": {},
                "h": {},
                "join": {},
                "object": {},
                "profile": {},
                "stroke": {},
                "stroke_width": {},
                "style": {},
                "w": {},
                "x": {},
                "y": {},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "anicraft",
        "cmd_draw_rect",
        "anicraft: Rectangle (command `draw.rect`). Params: {x, y, w, h, radius?, fill?, stroke?, stroke_width?, profile?, cap?, join?, style?, dash?, object?}",
        {
            "additionalProperties": True,
            "properties": {
                "cap": {},
                "dash": {},
                "fill": {},
                "h": {},
                "join": {},
                "object": {},
                "profile": {},
                "radius": {},
                "stroke": {},
                "stroke_width": {},
                "style": {},
                "w": {},
                "x": {},
                "y": {},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "anicraft",
        "cmd_file_export_png",
        "anicraft: Export Frame as PNG… (command `file.export_png`). Params: {path, frame? (in the current scene), scale?} Menu: File/Export.",
        {
            "additionalProperties": True,
            "properties": {"frame": {}, "path": {}, "scale": {}},
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_dimlinear",
        "cadcraft: Linear (command `dimlinear`). Params: {p1, p2, at, rotation? (degrees; default: horizontal/vertical from `at`), text?} | {object: hex, at} (associative) Menu: Dimension > Linear.",
        {
            "additionalProperties": True,
            "properties": {"at": {}, "p1": {}, "p2": {}, "rotation": {}, "text": {}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_layer_new",
        "cadcraft: New Layer (command `layer.new`). Params: {name, color?, linetype?, lineweight? (mm), current?: bool}",
        {
            "additionalProperties": True,
            "properties": {
                "color": {},
                "current": {"type": "boolean"},
                "linetype": {},
                "lineweight": {},
                "name": {},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_pline",
        "cadcraft: Polyline (command `pline`). Params: {vertices: [[x,y] | {p:[x,y], bulge, startWidth, endWidth}], closed?, width?} Menu: Draw > Polyline.",
        {
            "additionalProperties": True,
            "properties": {"closed": {}, "vertices": {"type": "array"}, "width": {}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_text",
        "cadcraft: Single Line Text (command `text`). Params: {at, text, height?, rotation? (degrees), justify?: L|C|R|M|TL|TC|TR|ML|MC|MR|BL|BC|BR} Menu: Draw > Text > Single Line Text.",
        {
            "additionalProperties": True,
            "properties": {
                "at": {},
                "height": {},
                "justify": {
                    "enum": [
                        "L",
                        "C",
                        "R",
                        "M",
                        "TL",
                        "TC",
                        "TR",
                        "ML",
                        "MC",
                        "MR",
                        "BL",
                        "BC",
                        "BR",
                    ],
                    "type": "string",
                },
                "rotation": {},
                "text": {},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "cadcraft",
        "cmd_zoom_extents",
        "cadcraft: Zoom Extents (command `zoom.extents`). Menu: View > Zoom > Extents.",
        {"additionalProperties": True, "properties": {}, "type": "object"},
        True,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_frame_create",
        "designcraft: Create Frame (command `frame.create`). Params: {spread?: index | {kind: doc|parent, index} (a parent spread: index into `parents` of document.inspect), rect: [x0,y0,x1,y1] (spread coords), shape?: rectangle|ellipse|polygon, content?: graphic|text|unassigned, sides?: 6, starInset?: 0–100 (%), text?: string, caret?: bool, vertical?: bool (text: a new vertical story)}",
        {
            "additionalProperties": True,
            "properties": {
                "caret": {"type": "boolean"},
                "content": {},
                "rect": {"type": "array"},
                "shape": {
                    "enum": ["rectangle", "ellipse", "polygon"],
                    "type": "string",
                },
                "sides": {},
                "spread": {},
                "starInset": {"maximum": 100, "minimum": 0, "type": "number"},
                "text": {"type": "string"},
                "vertical": {"type": "boolean"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_object_color",
        'designcraft: Apply Color (command `object.color`). Params: {color: "#rrggbb"|{c,m,y,k}(0..100)|[r,g,b](0..255)|{model: rgb|cmyk|gray, r,g,b|c,m,y,k|k}(0..1), target?: fill|stroke, text?: bool, ids?} — an unnamed colour (not in the Swatches panel until Add to Swatches) on the selection (with nothing selected, the colour of new shapes); `text`: on the selected text, or the text of the selected frames (Formatting Affects Text)',
        {
            "additionalProperties": True,
            "properties": {
                "color": {},
                "ids": {},
                "target": {"enum": ["fill", "stroke"], "type": "string"},
                "text": {"type": "boolean"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_text_exitToFrame",
        "designcraft: Select Frame (command `text.exitToFrame`). Params: {}",
        {"additionalProperties": True, "properties": {}, "type": "object"},
        True,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_text_selectStory",
        "designcraft: Select Story (command `text.selectStory`). Params: {frame, point} — all the text of the story under the point, threaded frames included",
        {
            "additionalProperties": True,
            "properties": {"frame": {}, "point": {}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "designcraft",
        "cmd_type_char",
        "designcraft: Character Formatting (command `type.char`). Params: {attrs: {fontFamily?, fontStyle?, size?, leading?: {kind:auto}|{kind:points,value}, tracking?, kerning?, hScale?, vScale?, baselineShift?, fill?, capitalization?, underline?, …}} → null, or, after a fontFamily or fontStyle change, {warnings} naming each font the text now resolves to that isn't available (still applied; a substitute draws the text)",
        {
            "additionalProperties": True,
            "properties": {"attrs": {"type": "object"}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_comp_new",
        "effectcraft: New Composition... (command `comp.new`). Params: {name?, width?, height?, frameRate?, duration? (s), startTime? (s) | startTimecode?, background? [r,g,b]|#hex, pixelAspect?, shutterAngle?, shutterPhase?, motionBlurSamples?, adaptiveSampleLimit? (16–256), preserveFrameRate?: bool, preserveResolution?: bool, renderer?: classic3D|advanced3D, anchor?, open?} Menu: Composition.",
        {
            "additionalProperties": True,
            "properties": {
                "adaptiveSampleLimit": {"description": "adaptiveSampleLimit? (16–256)"},
                "anchor": {"description": "anchor?"},
                "background": {"description": "background? [r,g,b]|#hex"},
                "duration": {"description": "duration? (s)"},
                "frameRate": {"description": "frameRate?"},
                "height": {"description": "height?"},
                "motionBlurSamples": {"description": "motionBlurSamples?"},
                "name": {"description": "name?"},
                "open": {"description": "open?"},
                "pixelAspect": {"description": "pixelAspect?"},
                "preserveFrameRate": {"description": "preserveFrameRate?: bool"},
                "preserveResolution": {"description": "preserveResolution?: bool"},
                "renderer": {"description": "renderer?: classic3D|advanced3D"},
                "shutterAngle": {"description": "shutterAngle?"},
                "shutterPhase": {"description": "shutterPhase?"},
                "startTime": {"description": "startTime? (s) | startTimecode?"},
                "startTimecode": {"description": "startTime? (s) | startTimecode?"},
                "width": {"description": "width?"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_comp_saveFrameAs",
        "effectcraft: File... (command `comp.saveFrameAs`). Params: {path (.png; with queue: an output path or template), time?, scale?, queue?: bool (add a Render Queue item from the Frame Default templates instead of writing now), transparent?: bool (default true)} Menu: Composition > Save Frame As.",
        {
            "additionalProperties": True,
            "properties": {
                "path": {
                    "description": "path (.png; with queue: an output path or template)"
                },
                "queue": {
                    "description": "queue?: bool (add a Render Queue item from the Frame Default templates instead of writing now)"
                },
                "scale": {"description": "scale?"},
                "time": {"description": "time?"},
                "transparent": {"description": "transparent?: bool (default true)"},
            },
            "required": ["path"],
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_file_exportLottie",
        "effectcraft: Lottie JSON... (command `file.exportLottie`). Params: {comp?, path (.json or .lottie), includeExpressions?: bool, textAsShapes?: bool} Menu: File > Export.",
        {
            "additionalProperties": True,
            "properties": {
                "comp": {"description": "comp?"},
                "includeExpressions": {"description": "includeExpressions?: bool"},
                "path": {"description": "path (.json or .lottie)"},
                "textAsShapes": {"description": "textAsShapes?: bool"},
            },
            "required": ["path"],
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_file_newProject",
        "effectcraft: New Project (command `file.newProject`). Menu: File > New.",
        {"additionalProperties": True, "properties": {}, "type": "object"},
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_layer_newSolid",
        "effectcraft: Solid... (command `layer.newSolid`). Params: {name?, color? #hex|[r,g,b], width?, height?, pixelAspect?} Menu: Layer > New.",
        {
            "additionalProperties": True,
            "properties": {
                "color": {"description": "color? #hex|[r,g,b]"},
                "height": {"description": "height?"},
                "name": {"description": "name?"},
                "pixelAspect": {"description": "pixelAspect?"},
                "width": {"description": "width?"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_layer_newText",
        "effectcraft: Text (command `layer.newText`). Params: {text?, name? (layer name; default the text), position? [x,y], box? [x,y,w,h] (paragraph text, comp space), vertical?, edit? (start editing), font?, style?, size?, fill?, stroke?, applyFill?, applyStroke?, strokeWidth?, tracking?, leading?, baselineShift?, hScale?, vScale?, tsume?, fauxBold?, fauxItalic?, allCaps?, smallCaps?, baseline?, superscript?, subscript?, kerning?, ligatures?, justify?, indentLeft?, indentRight?, indentFirst?, spaceBefore?, spaceAfter?, direction?, composer?, hangingPunctuation?, strokeOverFill?, lineJoin?} (attributes as layer.setText) Menu: Layer > New.",
        {
            "additionalProperties": True,
            "properties": {
                "allCaps": {"description": "allCaps?"},
                "applyFill": {"description": "applyFill?"},
                "applyStroke": {"description": "applyStroke?"},
                "baseline": {"description": "baseline?"},
                "baselineShift": {"description": "baselineShift?"},
                "box": {"description": "box? [x,y,w,h] (paragraph text, comp space)"},
                "composer": {"description": "composer?"},
                "direction": {"description": "direction?"},
                "edit": {"description": "edit? (start editing)"},
                "fauxBold": {"description": "fauxBold?"},
                "fauxItalic": {"description": "fauxItalic?"},
                "fill": {"description": "fill?"},
                "font": {"description": "font?"},
                "hScale": {"description": "hScale?"},
                "hangingPunctuation": {"description": "hangingPunctuation?"},
                "indentFirst": {"description": "indentFirst?"},
                "indentLeft": {"description": "indentLeft?"},
                "indentRight": {"description": "indentRight?"},
                "justify": {"description": "justify?"},
                "kerning": {"description": "kerning?"},
                "leading": {"description": "leading?"},
                "ligatures": {"description": "ligatures?"},
                "lineJoin": {"description": "lineJoin?"},
                "name": {"description": "name? (layer name; default the text)"},
                "position": {"description": "position? [x,y]"},
                "size": {"description": "size?"},
                "smallCaps": {"description": "smallCaps?"},
                "spaceAfter": {"description": "spaceAfter?"},
                "spaceBefore": {"description": "spaceBefore?"},
                "stroke": {"description": "stroke?"},
                "strokeOverFill": {"description": "strokeOverFill?"},
                "strokeWidth": {"description": "strokeWidth?"},
                "style": {"description": "style?"},
                "subscript": {"description": "subscript?"},
                "superscript": {"description": "superscript?"},
                "text": {"description": "text?"},
                "tracking": {"description": "tracking?"},
                "tsume": {"description": "tsume?"},
                "vScale": {"description": "vScale?"},
                "vertical": {"description": "vertical?"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_renderQueue_add",
        "effectcraft: Add to Render Queue (command `renderQueue.add`). Params: {comp?: id|name, template?: Render Settings template, format?: h264|hevc|av1|prores|uncompressed|webm|png|jpeg|tiff|exr|tga|gif|wav|aiff, output?: path|template, log?: errorsOnly|plusSettings|plusPerFrameInfo, quality?: best|draft|1-100 (jpeg, webm), resolution?: full|half|third|quarter|scale, proxyUse?, effects?, solo?, guideLayers?, colorDepth?, frameBlending?, fieldRender?, pulldown?, motionBlur?, timeSpan?: workArea|comp|custom, start?: s, end?: s, duration?: s, frameRate?: fps|null, skipExisting?: bool, storageOverflow?: bool, channels?: rgb|rgba|alpha, color?, bitrate?: kbps, webmBitrate?, keyframeInterval?, proresProfile?, profile?, level?, rateControl?, webmCodec?, audioBitrate?, opusApplication?, crop?, resize?, includeProjectLink?, audio?: auto|on|off, sampleRate?, audioChannels?, audioFormat?, loop?: bool (values as in setRenderSettings / setOutputModule)} Menu: Composition.",
        {
            "additionalProperties": True,
            "properties": {
                "audio": {"description": "audio?: auto|on|off"},
                "audioBitrate": {"description": "audioBitrate?"},
                "audioChannels": {"description": "audioChannels?"},
                "audioFormat": {"description": "audioFormat?"},
                "bitrate": {"description": "bitrate?: kbps"},
                "channels": {"description": "channels?: rgb|rgba|alpha"},
                "color": {"description": "color?"},
                "colorDepth": {"description": "colorDepth?"},
                "comp": {"description": "comp?: id|name"},
                "crop": {"description": "crop?"},
                "duration": {"description": "duration?: s"},
                "effects": {"description": "effects?"},
                "end": {"description": "end?: s"},
                "fieldRender": {"description": "fieldRender?"},
                "format": {
                    "description": "format?: h264|hevc|av1|prores|uncompressed|webm|png|jpeg|tiff|exr|tga|gif|wav|aiff"
                },
                "frameBlending": {"description": "frameBlending?"},
                "frameRate": {"description": "frameRate?: fps|null"},
                "guideLayers": {"description": "guideLayers?"},
                "includeProjectLink": {"description": "includeProjectLink?"},
                "keyframeInterval": {"description": "keyframeInterval?"},
                "level": {"description": "level?"},
                "log": {
                    "description": "log?: errorsOnly|plusSettings|plusPerFrameInfo"
                },
                "loop": {
                    "description": "loop?: bool (values as in setRenderSettings / setOutputModule)"
                },
                "motionBlur": {"description": "motionBlur?"},
                "opusApplication": {"description": "opusApplication?"},
                "output": {"description": "output?: path|template"},
                "profile": {"description": "profile?"},
                "proresProfile": {"description": "proresProfile?"},
                "proxyUse": {"description": "proxyUse?"},
                "pulldown": {"description": "pulldown?"},
                "quality": {"description": "quality?: best|draft|1-100 (jpeg, webm)"},
                "rateControl": {"description": "rateControl?"},
                "resize": {"description": "resize?"},
                "resolution": {
                    "description": "resolution?: full|half|third|quarter|scale"
                },
                "sampleRate": {"description": "sampleRate?"},
                "skipExisting": {"description": "skipExisting?: bool"},
                "solo": {"description": "solo?"},
                "start": {"description": "start?: s"},
                "storageOverflow": {"description": "storageOverflow?: bool"},
                "template": {"description": "template?: Render Settings template"},
                "timeSpan": {"description": "timeSpan?: workArea|comp|custom"},
                "webmBitrate": {"description": "webmBitrate?"},
                "webmCodec": {"description": "webmCodec?"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "effectcraft",
        "cmd_renderQueue_render",
        "effectcraft: Render (command `renderQueue.render`). Params: {wait?: bool (default true; the UI renders in the background)}",
        {
            "additionalProperties": True,
            "properties": {
                "wait": {
                    "description": "wait?: bool (default true; the UI renders in the background)"
                }
            },
            "type": "object",
        },
        True,
    ),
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
        True,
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
        True,
    ),
    UpstreamTool(
        "filmcraft",
        "cmd_file_exportMedia",
        'filmcraft: Media… (command `file.exportMedia`). Params: {"path":str,"preset":str?,"settings":ExportSettings?,"format":"h264|hevc|prores|dnxhr|apv|mjpeg|mxf-op1a|mxf-opatom|png|tiff|bmp|jpg|tga|dpx|exr|gif|wav|aiff|aac|flac"?,"audioCodec":"auto|aac|pcm|flac"?,"flacLevel":0..8=5,"width":u32?,"height":u32?,"fps":f64?,"bitrateKbps":u32?,"bitrateMode":"cbr|vbr1Pass|vbr2Pass|crf"?,"crf":0..51=23,"hardwareEncoding":"off|auto"?,"scale":f32=1,"audio":bool=true,"quality":0..100,"burnCaptions":bool=false,"alpha":bool=false,"exrCompression":"none|rle|zips|zip"?,"captionSidecar":"srt|vtt"?,"loudnessLufs":f64?,"proresProfile":"proxy|lt|standard|hq|4444|4444xq"?,"dnxProfile":"lb|sq|hq|hqx"?,"apvProfile":"422-10|422-12|444-10|444-12"?,"mxfVideoCodec":"dnxhr|proRes|h264"?,"sequence":id?,"range":"entire|inOut|workArea|custom"?,"startSeconds":f64?,"endSeconds":f64?,"wait":bool=false} Menu: File > Export.',
        {
            "additionalProperties": True,
            "properties": {
                "alpha": {"default": False, "type": "boolean"},
                "apvProfile": {},
                "audio": {"default": True, "type": "boolean"},
                "audioCodec": {
                    "enum": ["auto", "aac", "pcm", "flac"],
                    "type": "string",
                },
                "bitrateKbps": {"type": "integer"},
                "bitrateMode": {
                    "enum": ["cbr", "vbr1Pass", "vbr2Pass", "crf"],
                    "type": "string",
                },
                "burnCaptions": {"default": False, "type": "boolean"},
                "captionSidecar": {"enum": ["srt", "vtt"], "type": "string"},
                "crf": {"default": 23, "maximum": 51, "minimum": 0, "type": "number"},
                "dnxProfile": {"enum": ["lb", "sq", "hq", "hqx"], "type": "string"},
                "endSeconds": {"type": "number"},
                "exrCompression": {
                    "enum": ["none", "rle", "zips", "zip"],
                    "type": "string",
                },
                "flacLevel": {
                    "default": 5,
                    "maximum": 8,
                    "minimum": 0,
                    "type": "number",
                },
                "format": {
                    "enum": [
                        "h264",
                        "hevc",
                        "prores",
                        "dnxhr",
                        "apv",
                        "mjpeg",
                        "mxf-op1a",
                        "mxf-opatom",
                        "png",
                        "tiff",
                        "bmp",
                        "jpg",
                        "tga",
                        "dpx",
                        "exr",
                        "gif",
                        "wav",
                        "aiff",
                        "aac",
                        "flac",
                    ],
                    "type": "string",
                },
                "fps": {"type": "number"},
                "hardwareEncoding": {"enum": ["off", "auto"], "type": "string"},
                "height": {"type": "integer"},
                "loudnessLufs": {"type": "number"},
                "mxfVideoCodec": {
                    "enum": ["dnxhr", "proRes", "h264"],
                    "type": "string",
                },
                "path": {"type": "string"},
                "preset": {"type": "string"},
                "proresProfile": {},
                "quality": {"maximum": 100, "minimum": 0, "type": "number"},
                "range": {
                    "enum": ["entire", "inOut", "workArea", "custom"],
                    "type": "string",
                },
                "scale": {"default": 1, "type": "number"},
                "sequence": {},
                "settings": {},
                "startSeconds": {"type": "number"},
                "wait": {"default": False, "type": "boolean"},
                "width": {"type": "integer"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "filmcraft",
        "cmd_file_import",
        'filmcraft: Import… (command `file.import`). Params: {"paths":[str],"bin":binId?,"imageSequence":bool?,"replace":bool?} Menu: File.',
        {
            "additionalProperties": True,
            "properties": {
                "bin": {},
                "imageSequence": {"type": "boolean"},
                "paths": {"type": "array"},
                "replace": {"type": "boolean"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "filmcraft",
        "cmd_file_newProject",
        'filmcraft: Project… (command `file.newProject`). Params: {"name":str} Menu: File > New.',
        {
            "additionalProperties": True,
            "properties": {"name": {"type": "string"}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "filmcraft",
        "cmd_file_newSequenceFromClip",
        'filmcraft: Sequence From Clip (command `file.newSequenceFromClip`). Params: {"items":[id]?} Menu: File > New.',
        {
            "additionalProperties": True,
            "properties": {"items": {"type": "array"}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "filmcraft",
        "cmd_graphics_newText",
        'filmcraft: Text (command `graphics.newText`). Params: {"text":str="New Text","position":[x,y]? (point text: its alignment point on the first baseline; with `box`: the box\'s top-left corner),"box":[w,h]? (paragraph text wrapped in a box this size),"clip":id?,"newClip":bool?,"vertical":bool=false,"size":px=100,"font":str?,"fontStyle":str?,"seconds":f64=5,"track":index?,"time":ticks?} Menu: Graphics and Titles > New Layer.',
        {
            "additionalProperties": True,
            "properties": {"text": {"type": "string"}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "filmcraft",
        "cmd_timeline_trim",
        'filmcraft: Trim Edit (command `timeline.trim`). Params: {"clip":id,"edge":"in|out","mode":"regular|ripple","delta":ticks|"deltaFrames":i64,"linked":bool?}',
        {
            "additionalProperties": True,
            "properties": {
                "clip": {},
                "delta": {},
                "edge": {"enum": ["in", "out"], "type": "string"},
                "linked": {"type": "boolean"},
                "mode": {"enum": ["regular", "ripple"], "type": "string"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "lightcraft",
        "cmd_develop_wb",
        "White Balance (command `develop.wb`). Params: {mode: asShot|auto|daylight|cloudy|shade|tungsten|fluorescent|flash|custom, temp?, tint?}.",
        {"additionalProperties": True, "type": "object"},
        True,
    ),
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
        True,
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
        True,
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
        True,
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
        True,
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
        True,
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
        True,
    ),
    UpstreamTool(
        "soundcraft",
        "cmd_clip_gain",
        "soundcraft: Clip Gain (command `clip.gain`). Params: {clips?, db | delta_db}",
        {
            "additionalProperties": True,
            "properties": {"clips": {}, "db": {}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "soundcraft",
        "cmd_edit_fades_create",
        "soundcraft: Create... (command `edit.fades_create`). Params: {shape?: linear|equal power|s-curve|exponential|logarithmic, tracks?, start?, end?} or {clip: id, side: in|out, length: samples, shape?, curvature?: -1..1} Menu: Edit > Fades.",
        {
            "additionalProperties": True,
            "properties": {"end": {}, "shape": {}, "start": {}, "tracks": {}},
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "vectorcraft",
        "cmd_file_new",
        'vectorcraft: New… (command `file.new`). Params: {preset?: a name from file.newPresets (start from it; the other params change it), name?|title?: document name (default Untitled-N), width?: pt=612|"210 mm", height?: pt=792, units?: "Pixels"|"Points"|"Picas"|"Inches"|"Millimeters"|"Centimeters"|"Feet"|"Yards"|"Meters"|"Feet & Inches" (default: prefs unitsGeneral, as print presets; screen presets: Pixels), orientation?: "portrait"|"landscape" (swaps width and height to match), artboards?: n (1–1000), artboardLayout?: {layout?: "gridByRow"|"gridByColumn"|"row"|"column", columns?: n (default: all in one row), spacing?: pt=20, rightToLeft?: bool}, bleed?: pt|[top, bottom, left, right]|{top?, …} (0–72 pt), backgroundContents?: "transparent"|"white" (a white artboard background, not an object), colorMode?: "rgb"|"cmyk" (a CMYK document starts with CMYK swatches and stores the colours applied to it as CMYK), rasterEffectsPpi?: 72|150|300 (1–2400), previewMode?: "default"|"pixel"|"overprint" (o…',
        {
            "additionalProperties": True,
            "properties": {
                "artboardLayout": {"type": "object"},
                "artboards": {},
                "backgroundContents": {
                    "enum": ["transparent", "white"],
                    "type": "string",
                },
                "bleed": {},
                "colorMode": {"enum": ["rgb", "cmyk"], "type": "string"},
                "height": {"default": 792, "type": "number"},
                "name": {},
                "orientation": {"enum": ["portrait", "landscape"], "type": "string"},
                "preset": {},
                "previewMode": {
                    "enum": ["default", "pixel", "overprint"],
                    "type": "string",
                },
                "rasterEffectsPpi": {},
                "units": {},
                "width": {},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_insert_picture",
        'wordcraft: Pictures (command `insert.picture`). Params: {"path"?: string, "data"?: base64, "width"?: pt, "alt"?: string} Menu: Insert › Illustrations.',
        {
            "additionalProperties": True,
            "properties": {
                "alt": {"type": "string"},
                "data": {},
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                },
                "path": {"type": "string"},
                "width": {"type": "number"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_para_heading1",
        "wordcraft: Heading 1 (command `para.heading1`). Params: {} Menu: Home › Styles.",
        {
            "additionalProperties": True,
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_para_style",
        'wordcraft: Apply Style (command `para.style`). Params: {"style": string (name or id)} Menu: Home › Styles.',
        {
            "additionalProperties": True,
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                },
                "style": {"type": "string"},
            },
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "wordcraft",
        "cmd_text_newParagraph",
        "wordcraft: New Paragraph (command `text.newParagraph`). Params: {} Menu: Editing.",
        {
            "additionalProperties": True,
            "properties": {
                "doc": {
                    "description": "Id of the open document to work on (list_documents); the active document when left out. The active document stays active",
                    "minimum": 0,
                    "type": "integer",
                }
            },
            "type": "object",
        },
        True,
    ),
    # END generated command upstream tools (scripts/generate_command_tools.py)
)
