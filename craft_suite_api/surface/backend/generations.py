"""The generations that run without a question (CONN-CRAFT-SUITE-API-R017).

A generation makes a new media file and changes no other. The owner of the connector has
decided that it needs no question, because it is free for the account of the owner. Who
serves another account, for which a generation takes credits, keeps the write switch
``CRAFT_SUITE_API_ALLOW_WRITES`` off. To buy credits always asks.

Not here, so they ask: a generation that can also publish its result
(``creator_set_visibility``), the removal of a background, and the speech job, whose
answer shows a token without a type.
"""

from __future__ import annotations

__all__ = ["GENERATIONS", "GENERATION_WRITES"]

GENERATIONS = (
    "craft_suite_beeble_switchx_edit_video_gen_handler",
    "craft_suite_bytedance_seedream_5_lite_multi_function_imag_7c3fad",
    "craft_suite_bytedance_seedream_v4_multi_function_image_ge_71c88b",
    "craft_suite_bytedance_seedream_v4p5_multi_function_image_50f852",
    "craft_suite_flux_2_lora_edit_image_angle_handler",
    "craft_suite_flux_dev_juggernaut_inpaint_image_handler",
    "craft_suite_flux_pro_1_inpaint_image_handler",
    "craft_suite_flux_pro_kontext_max_edit_image_handler",
    "craft_suite_gemini_25_flash_edit_image_handler",
    "craft_suite_generate_flux_1_dev_text_to_image_handler",
    "craft_suite_generate_flux_1_schnell_text_to_image_handler",
    "craft_suite_generate_flux_pro_11_text_to_image_handler",
    "craft_suite_generate_flux_pro_11_ultra_text_to_image_handler",
    "craft_suite_generate_gpt_image_1_text_to_image_handler",
    "craft_suite_generate_hunyuan3d_v3_multi_function_object_handler",
    "craft_suite_generate_hunyuan_2_0_image_to_3d_handler",
    "craft_suite_generate_hunyuan_2_1_image_to_3d_handler",
    "craft_suite_generate_kling_1_6_pro_video_handler",
    "craft_suite_generate_kling_2_1_master_video_handler",
    "craft_suite_generate_kling_2_1_pro_video_handler",
    "craft_suite_generate_seedance_1_0_lite_image_to_video_handler",
    "craft_suite_generate_seedance_1_0_pro_image_to_video_handler",
    "craft_suite_generate_veo_2_image_to_video_handler",
    "craft_suite_generate_veo_3_fast_image_to_video_handler",
    "craft_suite_generate_veo_3_image_to_video_handler",
    "craft_suite_generate_worldlabs_marble_0p1_mini_splat_handler",
    "craft_suite_generate_worldlabs_marble_0p1_plus_splat_handler",
    "craft_suite_gpt_image_1_edit_image_handler",
    "craft_suite_gpt_image_1p5_multi_function_image_gen_handler",
    "craft_suite_kling_2p5_turbo_pro_multi_function_video_gen_handler",
    "craft_suite_kling_2p6_pro_multi_function_video_gen_handler",
    "craft_suite_kling_3p0_pro_multi_function_video_gen_handler",
    "craft_suite_kling_3p0_standard_multi_function_video_gen_handler",
    "craft_suite_nano_banana_2_multi_function_image_gen_handler",
    "craft_suite_nano_banana_multi_function_image_gen_handler",
    "craft_suite_nano_banana_pro_multi_function_image_gen_handler",
    "craft_suite_omni_api_image_generate_handler",
    "craft_suite_omni_api_video_generate_handler",
    "craft_suite_omni_gen_audio_generate_handler",
    "craft_suite_omni_gen_image_generate_handler",
    "craft_suite_omni_gen_mesh_generate_handler",
    "craft_suite_omni_gen_splat_generate_handler",
    "craft_suite_omni_gen_video_generate_handler",
    "craft_suite_qwen_edit_2511_edit_image_angle_handler",
    "craft_suite_qwen_edit_image_handler",
    "craft_suite_seedance_1p5_pro_multi_function_video_gen_handler",
    "craft_suite_seedance_2p0_multi_function_video_gen_handler",
    "craft_suite_seededit_3_edit_image_handler",
    "craft_suite_sora_2_multi_function_video_gen_handler",
    "craft_suite_sora_2_pro_multi_function_video_gen_handler",
    "craft_suite_veo_3p1_fast_multi_function_video_gen_handler",
    "craft_suite_veo_3p1_multi_function_video_gen_handler",
)

_WHY = "it makes a new media file, changes no other, and is free for the owner"
#: Arguments that were weighed: they set how many new files are made and how they look,
#: and ``estimate_only`` is read by the estimate alone.
_CONSIDERED = {
    "craft_suite_gpt_image_1p5_multi_function_image_gen_handler": ["output_format"],
    "craft_suite_omni_api_image_generate_handler": ["image_batch_count"],
    "craft_suite_omni_api_video_generate_handler": [
        "estimate_only",
        "video_batch_count",
    ],
    "craft_suite_omni_gen_image_generate_handler": ["image_batch_count"],
    "craft_suite_omni_gen_splat_generate_handler": ["disable_recaption"],
    "craft_suite_omni_gen_video_generate_handler": [
        "estimate_only",
        "video_batch_count",
    ],
    "craft_suite_seedance_2p0_multi_function_video_gen_handler": ["batch_count"],
}

GENERATION_WRITES = {
    name: {"why": _WHY, "considered": _CONSIDERED.get(name, [])} for name in GENERATIONS
}
