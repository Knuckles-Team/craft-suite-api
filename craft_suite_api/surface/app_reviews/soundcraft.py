"""What the soundcraft tools do, from https://github.com/storytold/soundcraft/tree/v0.17.1."""

from .review import AppReview

REVIEWS = {
    "soundcraft_bounce_mix": AppReview(
        "destructive", "bounce_mix", "write root", "writes an audio file"
    ),
    "soundcraft_execute": AppReview(
        "destructive",
        "execute",
        "any command",
        "runs any command, saving and exporting included",
    ),
    "soundcraft_import_audio": AppReview(
        "destructive", "import_audio", "session", "adds an audio file to a track"
    ),
    "soundcraft_inspect_session": AppReview(
        "read",
        "inspect_session",
        "open document",
        'nothing; docs/mcp.md: "Verify work"; returns the session as JSON',
    ),
    "soundcraft_list_commands": AppReview(
        "read",
        "list_commands",
        "app catalog",
        'nothing; docs/mcp.md: "Discover every command"',
    ),
    "soundcraft_new_session": AppReview(
        "destructive", "new_session", "session", "replaces the open session"
    ),
    "soundcraft_save_session": AppReview(
        "destructive",
        "save_session",
        "write root",
        "writes the session; may replace another file",
    ),
}
