"""What the vectorcraft tools do, from https://github.com/storytold/vectorcraft/tree/v0.21.1."""

from .review import AppReview

REVIEWS = {
    "vectorcraft_draw_path": AppReview(
        "destructive", "draw_path", "document", "adds a path"
    ),
    "vectorcraft_draw_shape": AppReview(
        "destructive", "draw_shape", "document", "adds a shape"
    ),
    "vectorcraft_export": AppReview(
        "destructive", "export", "write root", "writes an export file; may replace it"
    ),
    "vectorcraft_inspect_document": AppReview(
        "read",
        "inspect_document",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "vectorcraft_pathfinder": AppReview(
        "destructive",
        "pathfinder",
        "document",
        "combines objects and removes the originals",
    ),
    "vectorcraft_render_preview": AppReview(
        "read", "render_preview", "open document", "nothing; the app marks it read-only"
    ),
    "vectorcraft_select_tool": AppReview(
        "destructive", "select_tool", "session", "changes the active tool"
    ),
    "vectorcraft_transform": AppReview(
        "destructive", "transform", "document", "moves, turns, scales or copies objects"
    ),
}
