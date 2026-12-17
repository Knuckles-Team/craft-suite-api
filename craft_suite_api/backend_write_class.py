"""The governance class of a backend write (CONN-CRAFT-SUITE-API-R007).

``write_class`` is the one classifier the served-document repair runs: a
GET is a ``read``, and every other operation is classed by its path so the
governance middleware can refuse, confirm and audit it
(CONN-CRAFT-SUITE-API-R006, CONN-CRAFT-SUITE-API-R008).
"""

from __future__ import annotations

__all__ = ["ACCOUNT_SEGMENTS", "LOOKUP_TOKENS", "write_class", "write_is_destructive"]

#: Path segments that mark an account-class write.
ACCOUNT_SEGMENTS = (
    "accounts",
    "api_keys",
    "beta_keys",
    "billing",
    "create_account",
    "credits",
    "login",
    "logout",
    "mcp",
    "session",
    "session_token",
    "user",
    "user_bans",
    "user_referral_codes",
)

#: The path segment that classes a write on its own.
SEGMENT_CLASSES = {
    "generate": "generation",
    "omni_gen": "generation",
    "image_studio": "generation",
    "moderation": "moderation",
    **{segment: "account" for segment in ACCOUNT_SEGMENTS},
}


def write_class(method: str, path: str) -> str:
    """``read`` for GET; else the governance class of the write."""
    if method == "get":
        return "read"
    parts = path.strip("/").split("/")
    segment = parts[1] if len(parts) > 1 else ""
    if "upload" in parts:
        return "upload"
    if "generate" in parts:
        return "generation"
    return SEGMENT_CLASSES.get(segment, "write")


#: Write classes that spend credits, change an account or act as a moderator.
_DESTRUCTIVE_CLASSES = frozenset({"generation", "account", "moderation"})

#: Name tokens of a write that publishes to other people or queues paid work.
_PUBLISHING_TOKENS = frozenset(
    {"comment", "featured", "visibility", "enqueue", "alert"}
)

#: Name tokens of a class member that only estimates or looks something up.
LOOKUP_TOKENS = frozenset(
    {"cost", "estimate", "list", "lookup", "get", "info", "read", "search"}
)


def write_is_destructive(method: str, klass: str, operation: str) -> bool:
    """Whether a backend write is served as destructive.

    A DELETE, a generation that spends credits, a change to an account, a
    moderator's action, and a write that publishes to other people (a comment, a
    featured item, a visibility change) or queues paid work carry the
    declaration; a cost estimate or a lookup in those classes does not.
    """
    if klass == "read":
        return False
    if method.lower() == "delete":
        return True
    tokens = set(operation.lower().replace("-", "_").split("_"))
    if tokens & LOOKUP_TOKENS and not tokens & {"generate"}:
        return False
    if klass in _DESTRUCTIVE_CLASSES:
        return True
    if klass == "upload":
        return "updated" in tokens
    return bool(tokens & _PUBLISHING_TOKENS)
