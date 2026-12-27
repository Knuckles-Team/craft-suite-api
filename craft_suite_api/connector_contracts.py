"""The connector surface declarations (SCION-CONNECTOR-CONTROL-R916): tool-use contracts, links,
data locations, business roles and the declared upstream app tools.

The declarations live in the modules under ``craft_suite_api.surface``, each
holding its part verbatim in served order; this module re-exports the five
tuples the SDK surface loader reads.
"""

from craft_suite_api.surface.apps import (
    ACTIVATE_CONTRACTS,
    ACTIVATE_LINKS,
    APP_CONTRACTS,
    APP_LINKS,
)
from craft_suite_api.surface.backend import BACKEND_CONTRACTS, BACKEND_LINKS
from craft_suite_api.surface.backend.identifiers import PLAIN_FIELDS, PLAIN_TYPES
from craft_suite_api.surface.commands import CONTRACTS as COMMAND_CONTRACTS
from craft_suite_api.surface.commands import LINKS as COMMAND_LINKS
from craft_suite_api.surface.content import LOCATIONS, ROLES
from craft_suite_api.surface.upstream import UPSTREAM_TOOLS

__all__ = [
    "CONTRACTS",
    "LINKS",
    "LOCATIONS",
    "PLAIN_FIELDS",
    "PLAIN_TYPES",
    "ROLES",
    "UPSTREAM_TOOLS",
]

CONTRACTS = ACTIVATE_CONTRACTS + BACKEND_CONTRACTS + APP_CONTRACTS + COMMAND_CONTRACTS
LINKS = ACTIVATE_LINKS + BACKEND_LINKS + APP_LINKS + COMMAND_LINKS
