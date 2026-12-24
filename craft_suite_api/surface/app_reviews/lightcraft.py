"""What the lightcraft tools do, from https://github.com/storytold/lightcraft/tree/v0.18.1."""

from .review import AppReview

REVIEWS = {
    "lightcraft_command_batch": AppReview(
        "destructive",
        "command_batch",
        "any command",
        "runs several commands of any kind",
    ),
    "lightcraft_command_list": AppReview(
        "read", "command_list", "app catalog", "nothing; the app marks it read-only"
    ),
    "lightcraft_get_develop": AppReview(
        "read", "get_develop", "photo library", "nothing; the app marks it read-only"
    ),
    "lightcraft_import": AppReview(
        "destructive", "import", "library", "adds files to the photo library"
    ),
    "lightcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "lightcraft_list_controls": AppReview(
        "read", "list_controls", "app catalog", "nothing; the app marks it read-only"
    ),
    "lightcraft_query_photos": AppReview(
        "read", "query_photos", "photo library", "nothing; the app marks it read-only"
    ),
    "lightcraft_select_photos": AppReview(
        "destructive",
        "select_photos",
        "library",
        "replaces the selection that later edits act on",
    ),
    "lightcraft_set_develop": AppReview(
        "destructive",
        "set_develop",
        "library",
        "changes the develop settings of a photo",
    ),
}
