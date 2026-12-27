"""What the anicraft tools do, from https://github.com/storytold/anicraft/tree/v0.2.1."""

from .review import AppReview

REVIEWS = {
    "anicraft_anicraft_commands": AppReview(
        "read",
        "anicraft_commands",
        "app catalog",
        "nothing; the app marks it read-only",
    ),
    "anicraft_anicraft_document": AppReview(
        "read",
        "anicraft_document",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "anicraft_anicraft_render": AppReview(
        "read",
        "anicraft_render",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "anicraft_anicraft_run": AppReview(
        "destructive",
        "anicraft_run",
        "any command",
        "runs any command; may edit the document or replace a file",
    ),
    "anicraft_cmd_file_export_png": AppReview(
        "destructive", "cmd_file_export_png", "write root", "writes a PNG file"
    ),
}
