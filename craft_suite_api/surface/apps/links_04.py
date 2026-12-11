"""App functionality links, in served order (part 3)."""

from scion_sdk.surface_contracts import SurfaceLink

APP_LINKS = (
    SurfaceLink(
        "wordcraft-use",
        tools=(
            "wordcraft_inspect_document",
            "wordcraft_list_commands",
            "wordcraft_execute",
        ),
        prompts=("wordcraft-format_document",),
        skills=(),
    ),
    SurfaceLink(
        "wordcraft-use",
        tools=(
            "wordcraft_open_document",
            "wordcraft_get_text",
            "wordcraft_save_document",
        ),
        prompts=("wordcraft-open_and_review",),
        skills=(),
    ),
)
