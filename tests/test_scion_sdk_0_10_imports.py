"""Every scion_sdk import in this repository resolves on the pinned SDK release."""

from __future__ import annotations

import ast
import importlib
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", ".venv", "venv", "node_modules", "build", "dist", ".tox", "__pycache__"}


def _python_files() -> list[Path]:
    return [
        p
        for p in ROOT.rglob("*.py")
        if not (set(p.relative_to(ROOT).parts) & SKIP)
        and not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
    ]


def _is_sdk(name: str | None) -> bool:
    return bool(name) and (name == "scion_sdk" or name.startswith("scion_sdk."))


def _import_misses(rel: Path, node: ast.Import) -> list[str]:
    """Missing names from one ``import ...`` statement."""
    return [
        f"{rel}:{node.lineno} {alias.name}"
        for alias in node.names
        if _is_sdk(alias.name) and importlib.util.find_spec(alias.name) is None
    ]


def _from_misses(rel: Path, node: ast.ImportFrom) -> list[str]:
    """Missing modules and names from one ``from ... import ...`` statement."""
    if node.level != 0 or not _is_sdk(node.module):
        return []
    if importlib.util.find_spec(node.module) is None:
        return [f"{rel}:{node.lineno} {node.module}"]
    module = importlib.import_module(node.module)
    misses: list[str] = []
    for alias in node.names:
        if alias.name == "*" or hasattr(module, alias.name):
            continue
        if importlib.util.find_spec(f"{node.module}.{alias.name}") is None:
            misses.append(f"{rel}:{node.lineno} {node.module}.{alias.name}")
    return misses


def _file_misses(path: Path, rel: Path) -> list[str]:
    """Every unresolved scion_sdk name one file imports."""
    misses: list[str] = []
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            misses.extend(_import_misses(rel, node))
        elif isinstance(node, ast.ImportFrom):
            misses.extend(_from_misses(rel, node))
    return misses


@pytest.mark.spec("CONN-CRAFT-SUITE-API-R010")
def test_every_scion_sdk_import_resolves_on_the_pinned_release() -> None:
    missing = [
        miss
        for path in _python_files()
        for miss in _file_misses(path, path.relative_to(ROOT))
    ]
    assert not missing, (
        "scion_sdk names that do not exist on the pinned release:\n"
        + "\n".join(missing)
    )
