"""What the designcraft tools do, from https://github.com/storytold/designcraft/tree/v0.17.2."""

from .review import AppReview

REVIEWS = {
    "designcraft_batch": AppReview(
        "destructive", "batch", "any command", "runs several commands of any kind"
    ),
    "designcraft_execute": AppReview(
        "destructive",
        "execute",
        "any command",
        "runs any command, saving and exporting included",
    ),
    "designcraft_get_story": AppReview(
        "read", "get_story", "open document", "nothing; the app marks it read-only"
    ),
    "designcraft_inspect_document": AppReview(
        "read",
        "inspect_document",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "designcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "designcraft_new_document": AppReview(
        "destructive",
        "new_document",
        "session",
        "starts a new document and makes it active",
    ),
    "designcraft_open_document": AppReview(
        "destructive",
        "open_document",
        "read root",
        "opens a file and makes it the active document",
    ),
    "designcraft_place_image": AppReview(
        "destructive", "place_image", "document", "adds an image to the document"
    ),
    "designcraft_set_story_text": AppReview(
        "destructive",
        "set_story_text",
        "document",
        "replaces the whole text of a story",
    ),
}
