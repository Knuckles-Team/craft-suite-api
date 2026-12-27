"""What the photocraft tools do, from https://github.com/storytold/photocraft/tree/v0.20.2."""

from .review import AppReview

REVIEWS = {
    "photocraft_command_list": AppReview(
        "read", "command_list", "app catalog", "nothing; the app marks it read-only"
    ),
    "photocraft_doc_export": AppReview(
        "destructive",
        "doc_export",
        "write root",
        "writes an image file; may replace it",
    ),
    "photocraft_doc_export_layers": AppReview(
        "destructive",
        "doc_export_layers",
        "write root",
        "writes one file per layer; may replace them",
    ),
    "photocraft_doc_inspect": AppReview(
        "read", "doc_inspect", "open document", "nothing; the app marks it read-only"
    ),
    "photocraft_doc_open": AppReview(
        "destructive",
        "doc_open",
        "read root",
        "opens a file and makes it the active document",
    ),
    "photocraft_doc_select": AppReview(
        "destructive",
        "doc_select",
        "session",
        "changes the active document that later edits act on",
    ),
    "photocraft_session_list": AppReview(
        "read", "session_list", "session", "nothing; the app marks it read-only"
    ),
}
