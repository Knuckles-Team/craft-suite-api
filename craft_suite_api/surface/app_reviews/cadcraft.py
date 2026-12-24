"""What the cadcraft tools do, from https://github.com/storytold/cadcraft/tree/v0.17.1."""

from .review import AppReview

REVIEWS = {
    "cadcraft_command_line": AppReview(
        "destructive",
        "command_line",
        "any command",
        "runs whatever the typed line says, saving included",
    ),
    "cadcraft_execute": AppReview(
        "destructive",
        "execute",
        "any command",
        "runs any command, saving and exporting included",
    ),
    "cadcraft_find_text": AppReview(
        "read",
        "find_text",
        "open document",
        'nothing; docs/mcp.md: "Read-only (the texts command)"',
    ),
    "cadcraft_inspect_drawing": AppReview(
        "read",
        "inspect_drawing",
        "open document",
        "nothing; docs/mcp.md: counts, extents, layers and history; its method is in the app's list of methods that only read state",
    ),
    "cadcraft_list_commands": AppReview(
        "read",
        "list_commands",
        "app catalog",
        "nothing; docs/mcp.md: the command catalog; its method is in the app's list of methods that only read state",
    ),
    "cadcraft_new_drawing": AppReview(
        "destructive",
        "new_drawing",
        "session",
        "starts a new drawing and makes it active",
    ),
    "cadcraft_query_entities": AppReview(
        "destructive",
        "query_entities",
        "drawing",
        "documented as a filter over entities, but no statement that it only reads",
    ),
    "cadcraft_save": AppReview(
        "destructive",
        "save",
        "files",
        "writes the drawing or an export; may replace a file",
    ),
}
