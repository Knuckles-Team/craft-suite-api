"""CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012: the connector declares its whole surface."""

import pytest
from scion_sdk.testing.surface_check import surface_check

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012")


def test_the_served_surface_is_complete() -> None:
    """Contracts, links, locations, roles and agent prompts leave no gap."""
    assert surface_check("craft_suite_api") == []
