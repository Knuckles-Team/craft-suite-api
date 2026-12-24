"""What the deckcraft tools do, from https://github.com/storytold/deckcraft/tree/v0.15.1."""

from .review import AppReview

REVIEWS = {
    "deckcraft_add_shape": AppReview(
        "destructive", "add_shape", "presentation", "adds a shape to a slide"
    ),
    "deckcraft_add_slide": AppReview(
        "destructive", "add_slide", "presentation", "adds a slide"
    ),
    "deckcraft_add_text_box": AppReview(
        "destructive", "add_text_box", "presentation", "adds a text box to a slide"
    ),
    "deckcraft_export": AppReview(
        "destructive", "export", "write root", "writes export files; may replace them"
    ),
    "deckcraft_insert_chart": AppReview(
        "destructive", "insert_chart", "presentation", "adds a chart to a slide"
    ),
    "deckcraft_inspect_document": AppReview(
        "read",
        "inspect_document",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "deckcraft_new_presentation": AppReview(
        "destructive",
        "new_presentation",
        "session",
        "starts a new presentation and makes it active",
    ),
    "deckcraft_render_slide": AppReview(
        "read", "render_slide", "open document", "nothing; the app marks it read-only"
    ),
    "deckcraft_save_presentation": AppReview(
        "destructive",
        "save_presentation",
        "write root",
        "writes the presentation; may replace the file",
    ),
}
