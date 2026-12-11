"""The governance class of a backend write (CONN-CRAFT-SUITE-API-R007).

``write_class`` is the one classifier the served-document repair runs: a
GET is a ``read``, and every other operation is classed by its path so the
governance middleware can refuse, confirm and audit it
(CONN-CRAFT-SUITE-API-R006, CONN-CRAFT-SUITE-API-R008).
"""

from __future__ import annotations

__all__ = ["ACCOUNT_SEGMENTS", "write_class"]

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
