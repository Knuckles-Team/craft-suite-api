"""The ingest contract the artifact lineage of this connector is recorded under."""

from __future__ import annotations

import hashlib
from pathlib import Path

from scion_sdk.ingest import ContractSource

__all__ = ["CONTRACT"]

#: The local declaration: the data sources this connector ships.
_DECLARATION = Path(__file__).parent / "connector_sources.py"

# Row: CONN-CRAFT-SUITE-API-APPS-R020
CONTRACT = ContractSource(digest=hashlib.sha256(_DECLARATION.read_bytes()).hexdigest())
