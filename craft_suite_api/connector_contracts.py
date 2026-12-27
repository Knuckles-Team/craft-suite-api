"""The connector surface declarations (SCION-CONNECTOR-CONTROL-R916): tool-use contracts, links,
data locations, business roles and the declared upstream app tools.

The declarations live in the modules under ``craft_suite_api.surface``, each
holding its part verbatim in served order; this module re-exports the five
tuples the SDK surface loader reads.
"""

from craft_suite_api.surface.app_effects import EFFECTS as APP_EFFECTS
from craft_suite_api.surface.apps import APP_CONTRACTS, APP_LINKS
from craft_suite_api.surface.backend import BACKEND_CONTRACTS, BACKEND_LINKS
from craft_suite_api.surface.backend.generations import (
    GENERATION_WRITES,
    GENERATIONS,
)
from craft_suite_api.surface.backend.identifiers import PLAIN_FIELDS, PLAIN_TYPES
from craft_suite_api.surface.commands import CONTRACTS as COMMAND_CONTRACTS
from craft_suite_api.surface.commands import LINKS as COMMAND_LINKS
from craft_suite_api.surface.content import LOCATIONS, ROLES
from craft_suite_api.surface.upstream import UPSTREAM_TOOLS

__all__ = [
    "CONSEQUENCES",
    "CONTRACTS",
    "EFFECTS",
    "LINKS",
    "LOCATIONS",
    "PLAIN_FIELDS",
    "PLAIN_TYPES",
    "PLAIN_WRITES",
    "ROLES",
    "SENSITIVE",
    "UPSTREAM_TOOLS",
]

CONTRACTS = BACKEND_CONTRACTS + APP_CONTRACTS + COMMAND_CONTRACTS
LINKS = BACKEND_LINKS + APP_LINKS + COMMAND_LINKS

EFFECTS = {
    "craft_suite_add_media_file_tags_handler": "destructive",
    "craft_suite_bulk_add_folder_media_files_handler": "destructive",
    "craft_suite_bulk_add_subfolders_handler": "destructive",
    "craft_suite_bulk_add_tags_handler": "destructive",
    "craft_suite_bulk_list_media_file_tags_handler": "destructive",
    "craft_suite_bulk_move_folder_media_files_handler": "destructive",
    "craft_suite_bulk_remove_folder_media_files_handler": "destructive",
    "craft_suite_bulk_remove_subfolders_handler": "destructive",
    "craft_suite_bulk_set_tags_handler": "destructive",
    "craft_suite_change_media_file_animation_type_handler": "destructive",
    "craft_suite_change_media_file_engine_category_handler": "destructive",
    "craft_suite_change_media_file_visibility_handler": "destructive",
    "craft_suite_change_password_handler": "destructive",
    "craft_suite_clear_media_file_tags_handler": "destructive",
    "craft_suite_color_code_folder_handler": "destructive",
    "craft_suite_cover_image_folder_handler": "destructive",
    "craft_suite_create_account_handler": "destructive",
    "craft_suite_create_api_key_handler": "destructive",
    "craft_suite_create_beta_keys_handler": "destructive",
    "craft_suite_create_character_handler": "destructive",
    "craft_suite_create_comment_handler": "destructive",
    "craft_suite_create_featured_item_handler": "destructive",
    "craft_suite_create_folder_handler": "destructive",
    "craft_suite_create_mcp_session_handler": "destructive",
    "craft_suite_create_prompt_handler": "destructive",
    "craft_suite_create_referral_code_handler": "destructive",
    "craft_suite_create_user_bookmark_handler": "destructive",
    "craft_suite_delete_comment_handler": "destructive",
    "craft_suite_delete_mcp_session_handler": "destructive",
    "craft_suite_dismiss_finished_session_jobs_handler": "destructive",
    "craft_suite_edit_beta_key_distributed_flag_handler": "destructive",
    "craft_suite_edit_beta_key_note_handler": "destructive",
    "craft_suite_edit_character_handler": "destructive",
    "craft_suite_edit_email_handler": "destructive",
    "craft_suite_edit_username_handler": "destructive",
    "craft_suite_enqueue_face_fusion_workflow_handler": "destructive",
    "craft_suite_enqueue_fbx_to_gltf_handler": "destructive",
    "craft_suite_enqueue_gptsovits_model_download_handler": "destructive",
    "craft_suite_enqueue_infer_tts_handler": "destructive",
    "craft_suite_enqueue_live_portrait_workflow_handler": "destructive",
    "craft_suite_enqueue_studio_workflow_handler": "destructive",
    "craft_suite_enqueue_video_style_transfer_handler": "destructive",
    "craft_suite_enqueue_video_style_transfer_workflow_handler": "destructive",
    "craft_suite_estimate_image_cost_handler": "destructive",
    "craft_suite_estimate_video_cost_handler": "destructive",
    "craft_suite_google_sso_handler": "destructive",
    "craft_suite_log_app_active_user_handler": "destructive",
    "craft_suite_log_app_active_user_json_handler": "destructive",
    "craft_suite_log_browser_session_handler": "destructive",
    "craft_suite_log_web_referral_handler": "destructive",
    "craft_suite_login_handler": "destructive",
    "craft_suite_logout_handler": "destructive",
    "craft_suite_mark_minimax_job_failure_handler": "destructive",
    "craft_suite_mark_minimax_job_success_handler": "destructive",
    "craft_suite_moderation_ban_user_handler": "destructive",
    "craft_suite_moderation_send_alert_handler": "destructive",
    "craft_suite_moderator_add_banked_balance_to_wallet_handler": "destructive",
    "craft_suite_moderator_change_user_email_handler": "destructive",
    "craft_suite_moderator_create_wallet_for_user_handler": "destructive",
    "craft_suite_moderator_edit_user_feature_flags_handler": "destructive",
    "craft_suite_moderator_list_subscribing_users_by_signup_da_d3b6a3": "destructive",
    "craft_suite_moderator_list_users_by_signup_date_handler": "destructive",
    "craft_suite_moderator_user_lookup_by_stripe_customer_id_handler": "destructive",
    "craft_suite_moderator_user_lookup_handler": "destructive",
    "craft_suite_moderator_user_session_impersonation_request_handler": "destructive",
    "craft_suite_obtain_minimax_job_handler": "destructive",
    "craft_suite_omni_gen_audio_cost_handler": "destructive",
    "craft_suite_omni_gen_image_cost_handler": "destructive",
    "craft_suite_omni_gen_mesh_cost_handler": "destructive",
    "craft_suite_omni_gen_splat_cost_handler": "destructive",
    "craft_suite_omni_gen_video_cost_handler": "destructive",
    "craft_suite_omni_upload_audio_media_file_handler": "destructive",
    "craft_suite_omni_upload_image_media_file_handler": "destructive",
    "craft_suite_omni_upload_video_media_file_handler": "destructive",
    "craft_suite_redeem_beta_key_handler": "destructive",
    "craft_suite_refresh_mcp_session_handler": "destructive",
    "craft_suite_remove_image_background_handler": "destructive",
    "craft_suite_rename_folder_handler": "destructive",
    "craft_suite_rename_media_file_handler": "destructive",
    "craft_suite_rename_tag_handler": "destructive",
    "craft_suite_revoke_mcp_session_handler": "destructive",
    "craft_suite_search_model_weights_http_post_handler": "destructive",
    "craft_suite_set_media_file_cover_image_handler": "destructive",
    "craft_suite_set_media_file_tags_handler": "destructive",
    "craft_suite_set_model_weight_cover_image_handler": "destructive",
    "craft_suite_set_user_rating_handler": "destructive",
    "craft_suite_star_folder_handler": "destructive",
    "craft_suite_update_api_key_handler": "destructive",
    "craft_suite_update_gpt_image_job_status_handler": "destructive",
    "craft_suite_update_weight_handler": "destructive",
    "craft_suite_upload_audio_media_file_handler": "destructive",
    "craft_suite_upload_image_media_file_handler": "destructive",
    "craft_suite_upload_media_file_handler": "destructive",
    "craft_suite_upload_new_editor_2d_project_handler": "destructive",
    "craft_suite_upload_new_engine_asset_media_file_handler": "destructive",
    "craft_suite_upload_new_mood_board_project_handler": "destructive",
    "craft_suite_upload_new_scene_3d_project_handler": "destructive",
    "craft_suite_upload_new_scene_media_file_handler": "destructive",
    "craft_suite_upload_new_video_media_file_handler": "destructive",
    "craft_suite_upload_new_video_timeline_project_handler": "destructive",
    "craft_suite_upload_pmx_media_file_handler": "destructive",
    "craft_suite_upload_saved_scene_media_file_handler": "destructive",
    "craft_suite_upload_scene_snapshot_media_file_handler": "destructive",
    "craft_suite_upload_snapshot_media_file_handler": "destructive",
    "craft_suite_upload_spz_media_file_handler": "destructive",
    "craft_suite_upload_studio_shot_media_file_handler": "destructive",
    "craft_suite_upload_updated_editor_2d_project_handler": "destructive",
    "craft_suite_upload_updated_mood_board_project_handler": "destructive",
    "craft_suite_upload_updated_scene_3d_project_handler": "destructive",
    "craft_suite_upload_updated_video_timeline_project_handler": "destructive",
    "craft_suite_upload_video_media_file_handler": "destructive",
    "craft_suite_video_info_notes_handler": "destructive",
    "craft_suite_video_info_read_info_handler": "destructive",
    "craft_suite_video_info_upload_handler": "destructive",
    "craft_suite_get_api_key_handler": "destructive",
    "craft_suite_get_session_credits_handler": "read",
    "craft_suite_get_session_subscription_handler": "read",
    "craft_suite_list_api_keys_handler": "destructive",
    "craft_suite_list_beta_keys_handler": "destructive",
    "craft_suite_list_mcp_sessions_handler": "destructive",
    "craft_suite_list_media_files_by_batch_token_handler": "read",
    "craft_suite_list_session_jobs_handler": "read",
    "craft_suite_list_session_mesh_media_files_handler": "read",
    "craft_suite_list_session_project_media_files_handler": "read",
    "craft_suite_list_session_splat_media_files_handler": "read",
    "craft_suite_moderation_get_job_by_token_handler": "read",
    "craft_suite_moderation_list_debug_logs_for_token_handler": "read",
    "craft_suite_moderator_get_token_info_handler": "destructive",
    "craft_suite_moderator_list_user_session_impersonation_req_7e0981": "destructive",
    "craft_suite_moderator_list_user_session_impersonation_req_9d44f9": "destructive",
    "craft_suite_search_session_media_files_handler": "read",
    "craft_suite_session_info_handler": "read",
    "craft_suite_session_token_info_handler": "destructive",
    "craft_suite_stripe_create_checkout_session_json_handler": "destructive",
}

# The tools of the apps, from the documentation of each app.
EFFECTS.update(APP_EFFECTS)

EFFECTS.update(dict.fromkeys(GENERATIONS, "write"))
PLAIN_WRITES = GENERATION_WRITES

CONSEQUENCES = dict.fromkeys(GENERATIONS, ()) | {
    "craft_suite_moderator_add_banked_balance_to_wallet_handler": ("money",),
    "craft_suite_moderator_create_wallet_for_user_handler": ("money",),
    "craft_suite_stripe_create_checkout_session_json_handler": ("money",),
}

# What other programs wrote into a log can hold a secret that no filter finds.
SENSITIVE = {
    "craft_suite_moderation_list_all_debug_logs_handler": ("logs",),
    "craft_suite_moderation_list_debug_logs_for_token_handler": ("logs",),
    "craft_suite_moderation_list_debug_logs_for_user_handler": ("logs",),
    "craft_suite_moderator_list_staff_audit_logs_handler": ("logs",),
}
