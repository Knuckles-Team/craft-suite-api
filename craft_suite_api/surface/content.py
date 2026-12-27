"""The data locations and business roles the connector declares."""

from scion_sdk.surface_contracts import BusinessRole, DataLocation

LOCATIONS = (
    DataLocation(
        "craft-backend",
        ("Artifact",),
        "CRAFT_SUITE_API_BASE_URL",
        "craft_suite_list_media_files_handler",
        store="media library",
    ),
    DataLocation(
        "app-documents",
        ("CreativeWork", "Document"),
        "CRAFT_SUITE_READ_ROOTS",
        "anicraft_anicraft_commands",
        store="app sessions and file roots",
    ),
    DataLocation(
        "exchange-store",
        ("Artifact",),
        "SCION_EXCHANGE",
        "registry_status",
        store="exchange sinks",
    ),
)

ROLES = (
    BusinessRole(
        "brand-designer",
        tasks=("app-commands",),
        description="brand designer of the craft suite",
    ),
    BusinessRole(
        "marketing-asset-producer",
        tasks=("app-commands",),
        description="marketing asset producer of the craft suite",
    ),
    BusinessRole(
        "product-visualizer",
        tasks=("app-commands",),
        description="product visualizer of the craft suite",
    ),
    BusinessRole(
        "promo-video-editor",
        tasks=("app-commands",),
        description="promo video editor of the craft suite",
    ),
    BusinessRole(
        "sales-collateral-producer",
        tasks=("app-commands",),
        description="sales collateral producer of the craft suite",
    ),
)
