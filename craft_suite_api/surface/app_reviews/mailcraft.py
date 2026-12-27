"""What the mailcraft tools do, from https://github.com/UCS-Care-Group/mailcraft/tree/v0.15.0."""

from .review import AppReview

REVIEWS = {
    "mailcraft_inspect_mailbox": AppReview(
        "read", "inspect_mailbox", "open mailbox", "nothing; the app marks it read-only"
    ),
    "mailcraft_list_contacts": AppReview(
        "read", "list_contacts", "open mailbox", "nothing; the app marks it read-only"
    ),
    "mailcraft_list_folders": AppReview(
        "read", "list_folders", "open mailbox", "nothing; the app marks it read-only"
    ),
    "mailcraft_list_messages": AppReview(
        "read", "list_messages", "open mailbox", "nothing; the app marks it read-only"
    ),
    "mailcraft_open_mailbox": AppReview(
        "destructive",
        "open_mailbox",
        "files",
        "replaces the open mailbox of the session",
    ),
    "mailcraft_read_message": AppReview(
        "read", "read_message", "open mailbox", "nothing; the app marks it read-only"
    ),
    "mailcraft_save_mailbox": AppReview(
        "destructive",
        "save_mailbox",
        "files",
        "writes the mailbox file; may replace it",
    ),
    "mailcraft_status": AppReview(
        "read", "status", "session", "nothing; the app marks it read-only"
    ),
}
