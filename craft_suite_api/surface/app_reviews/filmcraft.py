"""What the filmcraft tools do, from https://github.com/storytold/filmcraft/tree/v0.17.1."""

from .review import AppReview

REVIEWS = {
    "filmcraft_command_list": AppReview(
        "read", "command_list", "app catalog", "nothing; the app marks it read-only"
    ),
    "filmcraft_command_run": AppReview(
        "destructive",
        "command_run",
        "any command",
        "runs any command, rendering to files included",
    ),
    "filmcraft_doc_inspect": AppReview(
        "read", "doc_inspect", "open document", "nothing; the app marks it read-only"
    ),
    "filmcraft_media_import": AppReview(
        "destructive", "media_import", "read root", "adds media files to the project"
    ),
    "filmcraft_project_inspect": AppReview(
        "read",
        "project_inspect",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "filmcraft_render_frame": AppReview(
        "read", "render_frame", "open document", "nothing; the app marks it read-only"
    ),
    "filmcraft_sequence_inspect": AppReview(
        "read",
        "sequence_inspect",
        "open document",
        "nothing; the app marks it read-only",
    ),
}
