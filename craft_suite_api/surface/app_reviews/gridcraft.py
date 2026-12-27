"""What the gridcraft tools do, from https://github.com/storytold/gridcraft/tree/v0.16.1."""

from .review import AppReview

REVIEWS = {
    "gridcraft_create_table": AppReview(
        "destructive", "create_table", "workbook", "formats a range as a table"
    ),
    "gridcraft_evaluate_formula": AppReview(
        "read",
        "evaluate_formula",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "gridcraft_execute_command": AppReview(
        "destructive",
        "execute_command",
        "any command",
        "runs any command, saving included",
    ),
    "gridcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "gridcraft_list_functions": AppReview(
        "read", "list_functions", "app catalog", "nothing; the app marks it read-only"
    ),
    "gridcraft_new_workbook": AppReview(
        "destructive",
        "new_workbook",
        "session",
        "starts a new workbook and makes it active",
    ),
    "gridcraft_open_workbook": AppReview(
        "destructive",
        "open_workbook",
        "read root",
        "opens a file and makes it the active workbook",
    ),
    "gridcraft_read_range": AppReview(
        "read", "read_range", "open document", "nothing; the app marks it read-only"
    ),
    "gridcraft_write_range": AppReview(
        "destructive", "write_range", "workbook", "replaces the values of cells"
    ),
}
