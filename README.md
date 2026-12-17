# Craft Suite

[Pages](https://knuckles-team.github.io/craft-suite-api/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=craft-suite-api) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/craft-suite-api)](https://pypi.org/project/craft-suite-api/) [![License](https://img.shields.io/pypi/l/craft-suite-api)](LICENSE) [![CI](https://github.com/Knuckles-Team/craft-suite-api/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/craft-suite-api/actions/workflows/connector.yml)

Use a Craft Suite creative backend: generate images, video, 3D objects and audio, organise your media in folders and tags, and follow generation jobs and credits.

## What you can ask

- Generate an image of a lighthouse at dusk and tell me what it will cost in credits.
- Turn my latest image into a short video and tell me when the job is finished.
- Put all my untagged images into a folder called Inbox and tag them draft.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Craft Suite tools")`. Arbora serves this connector as the fleet server `craft-suite-api`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `craft-suite-api`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install craft-suite-api
CRAFT_SUITE_API_BASE_URL=https://api.example.com CRAFT_SUITE_API_TOKEN_REF=env://CRAFT_SUITE_SESSION craft-suite-api --transport stdio
```

## Example

Returns the health of every tool group with its state and tool count; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "craft-suite-api",
        "tool": "registry_status",
        "arguments": {},
    },
)
```

## Tools by purpose

272 tools; 110 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Tool groups | See which groups of tools exist and show or hide them for this session. | `registry_activate`, `registry_deactivate` |
| Moderation and support | Moderator-only tools: ban users, read audit and debug logs, spending, wallets, feature flags and impersonation requests. | `craft_suite_moderation_ban_user_handler`, `craft_suite_moderation_send_alert_handler`, `craft_suite_moderator_add_banked_balance_to_wallet_handler`, `craft_suite_moderator_change_user_email_handler`, `craft_suite_moderator_create_wallet_for_user_handler`, `craft_suite_moderator_edit_user_feature_flags_handler`, `craft_suite_moderator_user_session_impersonation_request_handler` |
| Beta keys | Create, list, redeem and annotate beta access keys. | `craft_suite_create_beta_keys_handler`, `craft_suite_edit_beta_key_distributed_flag_handler`, `craft_suite_edit_beta_key_note_handler`, `craft_suite_redeem_beta_key_handler` |
| API keys and sessions | Create and manage API keys and MCP sessions, and sign in and out. | `craft_suite_change_password_handler`, `craft_suite_create_account_handler`, `craft_suite_create_api_key_handler`, `craft_suite_create_mcp_session_handler`, `craft_suite_create_referral_code_handler`, `craft_suite_delete_api_key_handler`, `craft_suite_delete_mcp_session_handler`, `craft_suite_delete_referral_code_handler`, `craft_suite_edit_email_handler`, `craft_suite_edit_username_handler`, `craft_suite_google_sso_handler`, `craft_suite_log_app_active_user_handler`, `craft_suite_log_app_active_user_json_handler`, `craft_suite_log_browser_session_handler`, `craft_suite_log_web_referral_handler`, `craft_suite_login_handler`, `craft_suite_logout_handler`, `craft_suite_refresh_mcp_session_handler`, `craft_suite_revoke_mcp_session_handler`, `craft_suite_update_api_key_handler` |
| Billing and credits | Read subscriptions and credits and start a checkout. | none |
| Cost estimates | Estimate the credit and dollar cost of an image, video, audio, mesh or splat generation before you run it. | none |
| Jobs | Follow, list, stop and clear generation jobs and read queue statistics. | `craft_suite_dismiss_finished_session_jobs_handler`, `craft_suite_mark_minimax_job_failure_handler`, `craft_suite_mark_minimax_job_success_handler`, `craft_suite_obtain_minimax_job_handler`, `craft_suite_terminate_inference_job_handler`, `craft_suite_update_gpt_image_job_status_handler` |
| Unified generation API | Generate audio, images, video, meshes and 3D splats through one API-key endpoint, list the models and upload source files. | `craft_suite_omni_api_image_generate_handler`, `craft_suite_omni_api_video_generate_handler`, `craft_suite_omni_gen_audio_generate_handler`, `craft_suite_omni_gen_image_generate_handler`, `craft_suite_omni_gen_mesh_generate_handler`, `craft_suite_omni_gen_splat_generate_handler`, `craft_suite_omni_gen_video_generate_handler`, `craft_suite_omni_upload_audio_media_file_handler`, `craft_suite_omni_upload_image_media_file_handler`, `craft_suite_omni_upload_video_media_file_handler` |
| Uploads | Upload audio, images, video, scenes, snapshots and editor, mood board, 3D scene and timeline projects. | `craft_suite_upload_audio_media_file_handler`, `craft_suite_upload_image_media_file_handler`, `craft_suite_upload_media_file_handler`, `craft_suite_upload_new_editor_2d_project_handler`, `craft_suite_upload_new_engine_asset_media_file_handler`, `craft_suite_upload_new_mood_board_project_handler`, `craft_suite_upload_new_scene_3d_project_handler`, `craft_suite_upload_new_scene_media_file_handler`, `craft_suite_upload_new_video_media_file_handler`, `craft_suite_upload_new_video_timeline_project_handler`, `craft_suite_upload_pmx_media_file_handler`, `craft_suite_upload_saved_scene_media_file_handler`, `craft_suite_upload_scene_snapshot_media_file_handler`, `craft_suite_upload_snapshot_media_file_handler`, `craft_suite_upload_spz_media_file_handler`, `craft_suite_upload_studio_shot_media_file_handler`, `craft_suite_upload_updated_editor_2d_project_handler`, `craft_suite_upload_updated_mood_board_project_handler`, `craft_suite_upload_updated_scene_3d_project_handler`, `craft_suite_upload_updated_video_timeline_project_handler`, `craft_suite_upload_video_media_file_handler` |
| Folders | Create, rename, colour, star and delete folders and move media files and subfolders between them. | `craft_suite_bulk_add_folder_media_files_handler`, `craft_suite_bulk_add_subfolders_handler`, `craft_suite_bulk_move_folder_media_files_handler`, `craft_suite_bulk_remove_folder_media_files_handler`, `craft_suite_bulk_remove_subfolders_handler`, `craft_suite_color_code_folder_handler`, `craft_suite_cover_image_folder_handler`, `craft_suite_create_folder_handler`, `craft_suite_delete_folder_handler`, `craft_suite_rename_folder_handler`, `craft_suite_star_folder_handler` |
| Tags | Add, replace, rename and remove tags on media files and list files by tag. | `craft_suite_add_media_file_tags_handler`, `craft_suite_bulk_add_tags_handler`, `craft_suite_bulk_set_tags_handler`, `craft_suite_clear_media_file_tags_handler`, `craft_suite_delete_tag_handler`, `craft_suite_rename_tag_handler`, `craft_suite_set_media_file_tags_handler` |
| Media files | List, search, read, rename, delete and change the visibility and type of media files. | `craft_suite_change_media_file_animation_type_handler`, `craft_suite_change_media_file_engine_category_handler`, `craft_suite_change_media_file_visibility_handler`, `craft_suite_delete_media_file_handler`, `craft_suite_rename_media_file_handler`, `craft_suite_set_media_file_cover_image_handler` |
| Model weights | Search, read, update and delete model weights and set their cover images. | `craft_suite_delete_weight_handler`, `craft_suite_set_model_weight_cover_image_handler`, `craft_suite_update_weight_handler` |
| Voice, conversion and video provenance | Download voice models, run text-to-speech, convert FBX files to glTF and detect whether a video was made with AI. | `craft_suite_enqueue_fbx_to_gltf_handler`, `craft_suite_enqueue_gptsovits_model_download_handler`, `craft_suite_enqueue_infer_tts_handler` |
| 3D objects and worlds | Generate 3D objects from images or text and 3D worlds as gaussian splats. | `craft_suite_generate_hunyuan3d_v3_multi_function_object_handler`, `craft_suite_generate_hunyuan_2_0_image_to_3d_handler`, `craft_suite_generate_hunyuan_2_1_image_to_3d_handler`, `craft_suite_generate_worldlabs_marble_0p1_mini_splat_handler`, `craft_suite_generate_worldlabs_marble_0p1_plus_splat_handler` |
| Video generation | Generate and edit video from text or images with several video models and run video workflows. | `craft_suite_beeble_switchx_edit_video_gen_handler`, `craft_suite_enqueue_face_fusion_workflow_handler`, `craft_suite_enqueue_live_portrait_workflow_handler`, `craft_suite_enqueue_studio_workflow_handler`, `craft_suite_enqueue_video_style_transfer_handler`, `craft_suite_enqueue_video_style_transfer_workflow_handler`, `craft_suite_generate_kling_1_6_pro_video_handler`, `craft_suite_generate_kling_2_1_master_video_handler`, `craft_suite_generate_kling_2_1_pro_video_handler`, `craft_suite_generate_seedance_1_0_lite_image_to_video_handler`, `craft_suite_generate_seedance_1_0_pro_image_to_video_handler`, `craft_suite_generate_veo_2_image_to_video_handler`, `craft_suite_generate_veo_3_fast_image_to_video_handler`, `craft_suite_generate_veo_3_image_to_video_handler`, `craft_suite_kling_2p5_turbo_pro_multi_function_video_gen_handler`, `craft_suite_kling_2p6_pro_multi_function_video_gen_handler`, `craft_suite_kling_3p0_pro_multi_function_video_gen_handler`, `craft_suite_kling_3p0_standard_multi_function_video_gen_handler`, `craft_suite_seedance_1p5_pro_multi_function_video_gen_handler`, `craft_suite_seedance_2p0_multi_function_video_gen_handler`, `craft_suite_sora_2_multi_function_video_gen_handler`, `craft_suite_sora_2_pro_multi_function_video_gen_handler`, `craft_suite_veo_3p1_fast_multi_function_video_gen_handler`, `craft_suite_veo_3p1_multi_function_video_gen_handler` |
| Image generation and editing | Generate, edit, inpaint and re-angle images and remove backgrounds with several image models. | `craft_suite_bytedance_seedream_5_lite_multi_function_imag_7c3fad`, `craft_suite_bytedance_seedream_v4_multi_function_image_ge_71c88b`, `craft_suite_bytedance_seedream_v4p5_multi_function_image_50f852`, `craft_suite_flux_2_lora_edit_image_angle_handler`, `craft_suite_flux_dev_juggernaut_inpaint_image_handler`, `craft_suite_flux_pro_1_inpaint_image_handler`, `craft_suite_flux_pro_kontext_max_edit_image_handler`, `craft_suite_gemini_25_flash_edit_image_handler`, `craft_suite_generate_flux_1_dev_text_to_image_handler`, `craft_suite_generate_flux_1_schnell_text_to_image_handler`, `craft_suite_generate_flux_pro_11_text_to_image_handler`, `craft_suite_generate_flux_pro_11_ultra_text_to_image_handler`, `craft_suite_generate_gpt_image_1_text_to_image_handler`, `craft_suite_gpt_image_1_edit_image_handler`, `craft_suite_gpt_image_1p5_multi_function_image_gen_handler`, `craft_suite_nano_banana_2_multi_function_image_gen_handler`, `craft_suite_nano_banana_multi_function_image_gen_handler`, `craft_suite_nano_banana_pro_multi_function_image_gen_handler`, `craft_suite_qwen_edit_2511_edit_image_angle_handler`, `craft_suite_qwen_edit_image_handler`, `craft_suite_remove_image_background_handler`, `craft_suite_seededit_3_edit_image_handler` |
| Characters and prompts | Create, edit and delete characters and read stored prompts. | `craft_suite_create_character_handler`, `craft_suite_create_prompt_handler`, `craft_suite_delete_character_handler`, `craft_suite_edit_character_handler` |
| Community | Comment on, bookmark, rate and feature items. | `craft_suite_create_comment_handler`, `craft_suite_create_featured_item_handler`, `craft_suite_create_user_bookmark_handler`, `craft_suite_delete_comment_handler`, `craft_suite_delete_featured_item_handler`, `craft_suite_delete_user_bookmark_handler`, `craft_suite_set_user_rating_handler` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `CRAFT_SUITE_API_BASE_URL` | yes | The HTTPS address of the backend, without a path; while it is unset every backend call is refused. |
| `CRAFT_SUITE_API_TOKEN_REF` | yes | A reference to your session credential, sent to the backend as the session header. |
| `CRAFT_SUITE_API_ALLOW_WRITES` | no | Set to true to allow changes and generation; each one still needs your confirmation. Off by default. |
| `CRAFT_SUITE_API_ALLOW_PLAINTEXT` | no | Set to true to allow a credential over plain http. Off by default. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
