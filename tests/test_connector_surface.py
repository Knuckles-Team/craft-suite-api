"""CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012: the connector declares its whole surface."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from scion_sdk.surface_contracts import load_surface
from scion_sdk.testing.surface_check import surface_check

from craft_suite_api.backend import NAMESPACE, tool_names

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012")

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1")
def test_the_served_surface_is_complete() -> None:
    """Contracts, links, locations, roles and agent prompts leave no gap."""
    assert surface_check("craft_suite_api") == []


def test_every_tool_that_a_prompt_names_is_declared() -> None:
    """A prompt cannot name a tool that no app serves."""
    declared = {tool.name for tool in load_surface("craft_suite_api").upstream_tools}
    served = declared | {f"{NAMESPACE}_{name}" for name in tool_names().values()}
    served.add("registry_status")
    for path in sorted((ROOT / "craft_suite_api" / "prompts").glob("*.json")):
        agent = json.loads(path.read_text(encoding="utf-8")).get("agent") or {}
        assert set(agent.get("tools") or ()) <= served, path.name


@pytest.mark.live_registry
@pytest.mark.spec("CONN-CRAFT-SUITE-API-APPS-R027")
def test_the_catalog_is_what_the_real_apps_serve() -> None:
    """``scripts/refresh_catalog.py --check`` with the apps of ``CRAFT_SUITE_APPS_DIR``."""
    apps = os.environ.get("CRAFT_SUITE_APPS_DIR", "")
    assert apps and Path(apps).is_dir(), "CRAFT_SUITE_APPS_DIR names no directory"
    script = str(ROOT / "scripts" / "refresh_catalog.py")
    done = subprocess.run(
        [sys.executable, script, "--check", "--apps", apps],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stdout
