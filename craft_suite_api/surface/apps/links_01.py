"""The app-namespace registry link."""

from scion_sdk.surface_contracts import SurfaceLink

ACTIVATE_LINKS = (
    SurfaceLink(
        "activate-app-namespace",
        tools=(
            "registry_list_namespaces",
            "registry_activate",
            "registry_status",
            "registry_deactivate",
        ),
        prompts=(
            "artcraft_specialist",
            "brand-designer",
            "craft-suite-operator",
            "marketing-asset-producer",
            "product-visualizer",
            "promo-video-editor",
            "sales-collateral-producer",
        ),
        skills=(),
    ),
)
