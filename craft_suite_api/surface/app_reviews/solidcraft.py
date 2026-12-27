"""What the solidcraft tools do, from https://github.com/tangency-labs/solidcraft/tree/v0.40.0-rc.2."""

from .review import AppReview

REVIEWS = {
    "solidcraft_body_topology": AppReview(
        "read", "body_topology", "open document", "nothing; the app marks it read-only"
    ),
    "solidcraft_check_parameters": AppReview(
        "destructive",
        "check_parameters",
        "design",
        "rebuilds the design with other values and puts it back; the app calls it an edit",
    ),
    "solidcraft_execute": AppReview(
        "destructive",
        "execute",
        "any command",
        "runs any command, writing and deleting files included",
    ),
    "solidcraft_export": AppReview(
        "destructive", "export", "files", "writes export files; may replace them"
    ),
    "solidcraft_inspect_design": AppReview(
        "read", "inspect_design", "open document", "nothing; the app marks it read-only"
    ),
    "solidcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "solidcraft_measure": AppReview(
        "read", "measure", "open document", "nothing; the app marks it read-only"
    ),
    "solidcraft_new_design": AppReview(
        "destructive",
        "new_design",
        "session",
        "replaces the open design; unsaved changes are lost",
    ),
    "solidcraft_set_parameter": AppReview(
        "destructive",
        "set_parameter",
        "design",
        "creates or changes a parameter and rebuilds the design",
    ),
}
