"""What the wordcraft tools do, from https://github.com/storytold/wordcraft/tree/v0.15.2."""

from .review import AppReview

REVIEWS = {
    "wordcraft_execute": AppReview(
        "destructive", "execute", "any command", "runs any command, saving included"
    ),
    "wordcraft_get_text": AppReview(
        "read", "get_text", "open document", "nothing; the app marks it read-only"
    ),
    "wordcraft_inspect_document": AppReview(
        "read",
        "inspect_document",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "wordcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "wordcraft_new_document": AppReview(
        "destructive",
        "new_document",
        "session",
        "starts a new document and makes it active",
    ),
    "wordcraft_open_document": AppReview(
        "destructive",
        "open_document",
        "read root",
        "opens a file and makes it the active document",
    ),
    "wordcraft_save_document": AppReview(
        "destructive",
        "save_document",
        "write root",
        "writes the document; may replace the file",
    ),
    "wordcraft_select_text": AppReview(
        "destructive",
        "select_text",
        "document",
        "changes the selection that later edits act on",
    ),
    "wordcraft_type_text": AppReview(
        "destructive", "type_text", "document", "replaces the selection or adds text"
    ),
}
