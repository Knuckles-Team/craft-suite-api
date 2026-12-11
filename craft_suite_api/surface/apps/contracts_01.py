"""The app-namespace registry tool-use contract."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

ACTIVATE_CONTRACTS = (
    ToolUseContract(
        "activate-app-namespace",
        (
            ToolStep("registry_list_namespaces", params=(), result=("namespaces",)),
            ToolStep(
                "registry_activate",
                params=("namespace",),
                result=("namespace", "tools"),
                refusals=(
                    Refusal("APP_WARMING", "the app engine has not finished starting"),
                ),
            ),
            ToolStep("registry_status", params=(), result=("namespaces",)),
            ToolStep(
                "registry_deactivate", params=("namespace",), result=("namespace",)
            ),
        ),
        "Activate an app namespace before calling its tools, and release it afterwards.",
    ),
)
