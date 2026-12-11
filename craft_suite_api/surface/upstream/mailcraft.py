"""The declared mailcraft upstream tools, in served order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "mailcraft",
        "inspect_mailbox",
        "Accounts and how much of everything the mailbox holds.",
        {"properties": {}, "required": [], "type": "object"},
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "list_contacts",
        "People of every account, unless `account` names one, optionally filtered by name, company or address.",
        {
            "properties": {
                "account": {
                    "description": "all, here (this computer) or an account's id"
                },
                "query": {"description": "Filter", "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "list_folders",
        "Every account's folder tree with message and unread counts.",
        {"properties": {}, "required": [], "type": "object"},
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "list_messages",
        "The message list of a folder, newest first, optionally narrowed by a search (from:, subject:, has:attachment, is:unread, before:/after:YYYY-MM-DD…).",
        {
            "properties": {
                "account": {
                    "description": "Whose folder `folder` means, and only with it: an account that is there, and the folder has to be that account's. Without it, a kind is of the account in view, and a path is looked for there before any other account. list_folders says each account's id",
                    "type": "number",
                },
                "folder": {
                    "description": "Folder id, kind (inbox, sent, drafts, deleted, junk, archive, outbox) or path (default: the folder in view)",
                    "type": "string",
                },
                "limit": {
                    "description": "Most messages to return (default 50)",
                    "type": "number",
                },
                "query": {"description": "Search", "type": "string"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "open_mailbox",
        "Open a .",
        {
            "properties": {
                "path": {"description": "Mailbox file path", "type": "string"},
                "sample": {"type": "boolean"},
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "read_message",
        "One message in full: sender and recipients, body text, attachments, and `authentication` (spf, dkim, dkimDomain, dmarc: what the account's own mail server wrote in its topmost Authentication-Results; absent when it wrote none; dkimDomain is the signer's choice, so it comes framed).",
        {
            "properties": {"id": {"description": "Message id", "type": "number"}},
            "required": ["id"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "save_mailbox",
        "Save the mailbox to a .",
        {
            "properties": {
                "path": {
                    "description": "File path; omit to save in place",
                    "type": "string",
                }
            },
            "required": [],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "send_message",
        "Write and send a new message.",
        {
            "properties": {
                "bcc": {"description": "Bcc", "type": "string"},
                "body": {"description": "Text", "type": "string"},
                "cc": {"description": "Cc", "type": "string"},
                "confirmed": {"type": "boolean"},
                "moveToBcc": {"type": "boolean"},
                "subject": {"description": "Subject", "type": "string"},
                "to": {"description": "Recipients, separated by ;", "type": "string"},
            },
            "required": ["to", "subject", "body"],
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "mailcraft",
        "status",
        "Whether the mailbox is open.",
        {"properties": {}, "required": [], "type": "object"},
        False,
    ),
)
