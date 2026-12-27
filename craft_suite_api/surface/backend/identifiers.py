"""Which answers of the backend hold the key of a record and no secret (R016).

The backend calls the primary key of a record its token, and a credential too. Its
description gives both a type. ``PLAIN_TYPES`` names the types of keys, and the SDK finds
the fields. ``PLAIN_FIELDS`` names the places where the description forgets the type.
"""

__all__ = ["PLAIN_FIELDS", "PLAIN_TYPES"]

PLAIN_TYPES = {
    "BatchGenerationToken": "the primary key of a batch; list the media files of it",
    "CharacterToken": "the primary key of a character; it opens nothing",
    "CommentToken": "the primary key of a comment; it opens nothing",
    "DebugLogEventToken": "the number of a logged event; list its log rows",
    "FolderToken": "the primary key of a folder; it opens nothing",
    "InferenceJobToken": "the primary key of a job; ask for its status",
    "MediaFileToken": "the primary key of a media file; it opens nothing",
    "ModelWeightToken": "the primary key of a model; it opens nothing",
    "PromptToken": "the primary key of a prompt; it opens nothing",
    "StaffAuditLogToken": "the primary key of an audit entry; it opens nothing",
    "TagToken": "the primary key of a tag; it opens nothing",
    "UploadVideoNoteToken": "the primary key of a note; it opens nothing",
    "UploadedVideoToken": "the primary key of a video; it opens nothing",
    "UserBookmarkToken": "the primary key of a bookmark; it opens nothing",
    "UserReferralCodeToken": "the primary key of a referral code; not the code itself",
    "UserSpendEventToken": "the primary key of a spend event; it opens nothing",
    "UserSubscriptionToken": "the primary key of a subscription; it opens nothing",
    "UserToken": "the primary key of a user; a session has a type of its own",
    "WalletLedgerEntryToken": "the primary key of a ledger entry; it opens nothing",
    "WalletToken": "the primary key of a wallet; it opens nothing",
}

_MADE = "the media file that the finished job made; the next tool reads it"
_MODEL = "the primary key of the model that the job used"
_RATED = "the primary key of the record that the caller asked for"
_ORIGIN = "the primary key of the model that made the file"

PLAIN_FIELDS = {
    "craft_suite_batch_get_inference_job_status_handler": {
        "job_states[].maybe_result.entity_token": _MADE,
        "job_states[].request.maybe_model_token": _MODEL,
    },
    "craft_suite_batch_get_user_bookmarks_handler": {
        "bookmarks[].entity_token": _RATED
    },
    "craft_suite_batch_get_user_rating_handler": {"ratings[].entity_token": _RATED},
    "craft_suite_get_inference_job_status_handler": {
        "state.maybe_result.entity_token": _MADE,
        "state.request.maybe_model_token": _MODEL,
    },
    "craft_suite_list_featured_media_files_handler": {
        "results[].maybe_origin_model_token": _ORIGIN
    },
    "craft_suite_list_media_files_by_batch_token_handler": {
        "results[].maybe_origin_model_token": _ORIGIN
    },
    "craft_suite_list_media_files_for_user_handler": {
        "results[].maybe_origin_model_token": _ORIGIN
    },
    "craft_suite_list_media_files_handler": {
        "results[].maybe_origin_model_token": _ORIGIN
    },
    "craft_suite_list_pinned_media_files_handler": {
        "results[].maybe_origin_model_token": _ORIGIN
    },
    "craft_suite_list_session_jobs_handler": {
        "jobs[].maybe_result.entity_token": _MADE,
        "jobs[].request.maybe_model_token": _MODEL,
    },
    "craft_suite_list_user_bookmarks_for_user_handler": {
        "results[].details.entity_token": "the primary key of the bookmarked record"
    },
    "craft_suite_moderation_get_job_by_token_handler": {
        "job.maybe_model_token": _MODEL,
        "job.maybe_wallet_ledger_entry_token": "the primary key of the entry that paid",
        "job.on_success_result_batch_token": "the primary key of the batch that it made",
        "job.on_success_result_entity_token": _MADE,
    },
    "craft_suite_moderator_list_staff_audit_logs_handler": {
        "audit_logs[].maybe_entity_token": "the primary key of the changed record"
    },
    "craft_suite_omni_api_batch_get_job_status_handler": {
        "job_states[].maybe_result.entity_token": _MADE,
        "job_states[].request.maybe_model_token": _MODEL,
    },
    "craft_suite_omni_api_get_job_status_handler": {
        "state.maybe_result.entity_token": _MADE,
        "state.request.maybe_model_token": _MODEL,
    },
}
