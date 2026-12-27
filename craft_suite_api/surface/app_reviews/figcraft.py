"""What the figcraft tools do, from https://github.com/storytold/figcraft/tree/v0.15.1."""

from .review import AppReview

REVIEWS = {
    "figcraft_batch": AppReview(
        "destructive", "batch", "any command", "runs several commands of any kind"
    ),
    "figcraft_create_node": AppReview(
        "destructive", "create_node", "document", "adds a layer"
    ),
    "figcraft_get_node": AppReview(
        "read", "get_node", "open document", "nothing; the app marks it read-only"
    ),
    "figcraft_inspect_document": AppReview(
        "read",
        "inspect_document",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "figcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "figcraft_run_command": AppReview(
        "destructive",
        "run_command",
        "any command",
        "runs any command, publishing and exporting included",
    ),
    "figcraft_select": AppReview(
        "destructive",
        "select",
        "document",
        "replaces the selection that later edits act on",
    ),
    "figcraft_set_properties": AppReview(
        "destructive", "set_properties", "document", "changes the properties of layers"
    ),
}
