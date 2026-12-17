"""What Craft Suite provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)

DECLARATION = ConnectorDeclaration(
    title="Craft Suite",
    capabilities=(
        CapabilityClaim(id="image_gen", tool="craft_suite_generate_flux_1_dev_text_to_image_handler"),
    ),
)
