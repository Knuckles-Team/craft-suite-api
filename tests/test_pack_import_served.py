"""CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008: the packaged content imports cleanly and answers a class query.

The hot path of the content tier: the served ``ConnectorPack.Import`` of
the pack built from the packaged content (``scion_sdk.artifacts.pack``),
against a loopback medulla engine. The receipt must hold no ontology
warning (no ``ONTOLOGY_ORPHAN``), and the class queries over
``:Application`` and ``:Task`` must reach the pack's new subclasses
``:App`` and ``:UseCase``.

The served path needs the engine server binary (``medulla[server]``,
resolved by ``medulla.server_binary.resolve_server_binary``; the
deployment name is ``epistemic-graph-server``). Without it the test skips
with a clear reason: the in-process native engine exposes no
``ConnectorPack`` operation, so the import can only be proven served.
"""

from __future__ import annotations

import asyncio
import importlib
import importlib.metadata
import shutil
import signal
import subprocess
import tempfile
import time
from collections import Counter
from pathlib import Path
from typing import Any

import pytest

pytestmark = pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008")

#: The packaged connector's fleet name and ontology namespace.
CONNECTOR = "craft-suite-api"
KG = "https://knuckles-team.github.io/ontology/connector/craft-suite-api#"

#: One tenant/principal for the import authority. The engine runs
#: authenticated, with one enrolled system signer: the importer a connector
#: is bound to must be a verified agent id, so the principal is that signer's
#: agent id and every client of the engine carries its verified context.
TENANT = "tenant:csa-test"
PRINCIPAL = "service:connector"
IMPORTER = PRINCIPAL
AUDIENCE = "medulla"
POLICY = "policy:current"
GRAPH = "csa-live"
_SECRET = "csa-live-engine-" + "test-secret-0123456789abcdef"  # nosec B105  # sanitizer:ignore - synthetic engine test fixture
_SIGNER_KEY = "csa-live-engine-" + "signer-key-0123456789abcdef"  # nosec B105  # sanitizer:ignore - synthetic engine test fixture
_DATA_KEY = "csa-live-engine-" + "encryption-key-0123456789abcdef"  # nosec B105


def _verified_context(roles: list[str], scopes: list[str]) -> dict[str, object]:
    return {
        "principal": PRINCIPAL,
        "tenant": TENANT,
        "audience": AUDIENCE,
        "agent_id": PRINCIPAL,
        "roles": roles,
        "scopes": scopes,
        "policy_version": POLICY,
        "delegation": [],
    }


#: The prefix of one engine's runtime directory. The engine binds its
#: loopback socket through a Linux ``sun_path`` address, so the socket path
#: must stay shorter than ``SUN_LEN`` (108 bytes including the terminator);
#: the engine refuses a longer path at startup. A pytest ``tmp_path`` under
#: a deep temporary root exceeds that limit, so the engine's socket and
#: storage live in a short-lived directory created directly under the
#: temporary root with this short prefix instead.
RUNTIME_PREFIX = "csa-eng-"


def _engine_runtime_dir() -> Path:
    """One short-lived runtime directory for one engine's socket and storage.

    The directory is placed under the first temporary-root candidate whose
    engine socket path stays well below the engine's ``SUN_LEN`` limit. The
    caller deletes the directory (and everything under it) when its engine
    stops.
    """
    bases = (tempfile.gettempdir(), "/var/tmp", "/tmp")
    base = next(
        (
            candidate
            for candidate in bases
            if len(candidate) + len(RUNTIME_PREFIX) + 8 + len("/medulla.sock") < 96
        ),
        "/tmp",
    )
    return Path(tempfile.mkdtemp(prefix=RUNTIME_PREFIX, dir=base))


#: The two class queries of the spec row: each core class must reach the
#: pack's new subclass.
CORE = "https://knuckles-team.github.io/ontology/core#"
CLASS_QUERIES = (
    ("Application", "App"),
    ("Task", "UseCase"),
)


def _engine_binary() -> str | None:
    """The loopback engine binary, or ``None`` when the served path is absent."""
    try:
        from medulla.server_binary import resolve_server_binary
    except ImportError:
        resolve_server_binary = None
    if resolve_server_binary is not None:
        try:
            return resolve_server_binary()
        except Exception:  # ServerBinaryNotFoundError
            pass
    # The deployment name of the same binary.
    for name in ("epistemic-graph-server", "medulla-server"):
        found = shutil.which(name)
        if found is not None:
            return found
    return None


async def _wait_for_engine(process: subprocess.Popen, socket_path: Path) -> Any:
    """Connect to the engine once its loopback socket answers.

    The wait ends when the engine answers or when the engine process exits;
    there is no wall-clock deadline to race a loaded host.
    """
    import asyncio

    from medulla.client import MedullaClient

    while True:
        if process.poll() is not None:
            raise AssertionError("the loopback engine exited while starting")
        if socket_path.exists():
            try:
                return await MedullaClient.connect(
                    socket_path=str(socket_path),
                    auth_secret=_SECRET,
                    verified_context=_verified_context(["connector"], ["*"]),
                )
            except (OSError, ConnectionError):
                pass
        await asyncio.sleep(0.05)


def _bootstrap(socket_path: Path) -> None:
    """Enroll the system signer and create the tenant graph."""
    from medulla.client import SyncMedullaClient

    client = SyncMedullaClient.connect(
        socket_path=str(socket_path),
        auth_secret=_SECRET,
        verified_context=_verified_context([], ["security:bootstrap"]),
    )
    try:
        client.consensus.bootstrap_system_identity(
            agent_id=PRINCIPAL, signer_id=PRINCIPAL, signer_key=_SIGNER_KEY
        )
    finally:
        client.close()
    client = SyncMedullaClient.connect(
        socket_path=str(socket_path),
        auth_secret=_SECRET,
        verified_context=_verified_context(["test"], ["*"]),
    )
    try:
        client.tenants.create(GRAPH)
    finally:
        client.close()


def _engine_env(runtime: Path) -> dict[str, str]:
    import json
    import os

    (runtime / "security").mkdir()
    return {
        **os.environ,
        "GRAPH_SERVICE_AUTH_SECRET": _SECRET,
        "MEDULLA_AUDIENCE": AUDIENCE,
        "MEDULLA_TENANT": TENANT,
        "MEDULLA_POLICY_VERSION": POLICY,
        "MEDULLA_REQUIRE_OIDC": "false",
        "MEDULLA_SECURITY_STATE_DIR": str(runtime / "security"),
        "MEDULLA_SIGNER_KEYS_JSON": json.dumps(
            {
                PRINCIPAL: {
                    "key": _SIGNER_KEY,
                    "allowed_roles": [],
                    "may_grant_system": True,
                }
            }
        ),
        "MEDULLA_ENCRYPTION_KEY": _DATA_KEY,
    }


async def start_engine(binary: str) -> tuple[Any, Path, subprocess.Popen, Path]:
    """Start an authenticated engine; return ``(client, socket, process, runtime)``."""
    runtime = _engine_runtime_dir()
    socket_path = runtime / "medulla.sock"
    persist_dir = runtime / "persist"
    persist_dir.mkdir()
    env = _engine_env(runtime)
    process = subprocess.Popen(
        [
            binary,
            "--socket-path",
            str(socket_path),
            "--auth-secret",
            _SECRET,
            "--persist-dir",
            str(persist_dir),
        ],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    try:
        client = await _wait_for_engine(process, socket_path)
        _bootstrap(socket_path)
    except BaseException:
        await stop_engine(None, process, runtime)
        raise
    return client, socket_path, process, runtime


async def stop_engine(client: Any, process: subprocess.Popen, runtime: Path) -> None:
    """Close the client and reap the engine; the engine is killed if it ignores SIGTERM."""
    if client is not None:
        await client.close()
    process.send_signal(signal.SIGTERM)
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()
    shutil.rmtree(runtime, ignore_errors=True)


@pytest.fixture
async def loopback_engine():
    """A loopback medulla engine on a private socket, or a clean skip.

    Yields ``(client, socket_path)``. The engine's socket and storage live in
    one short-lived runtime directory: the engine refuses socket paths at or
    above its ``SUN_LEN`` limit, which a pytest ``tmp_path`` under a deep
    temporary root can exceed.
    """
    binary = _engine_binary()
    if binary is None:
        pytest.skip(
            "the medulla server binary (medulla[server], e.g. "
            "epistemic-graph-server) is not installed; the served "
            "ConnectorPack.Import path needs a loopback engine"
        )
    client, socket_path, process, runtime = await start_engine(binary)
    try:
        yield client, socket_path
    finally:
        await stop_engine(client, process, runtime)


async def _pack() -> Any:
    """Capture the packaged content into its connector pack archive."""
    from scion_sdk.artifacts.pack import build_connector_content_pack
    from scion_sdk.mcp.content import ConnectorContent

    package = importlib.import_module("craft_suite_api")
    root = Path(list(package.__path__)[0])
    content = ConnectorContent.for_package(
        "craft_suite_api", root, importlib.metadata.version("craft-suite-api")
    )
    assert content.connector == CONNECTOR
    return await build_connector_content_pack(content)


async def _bind_importer(client: Any, context: Any) -> None:
    """Bind the connector to the loopback principal (the engine re-binds the context)."""
    key = f"phase4:{CONNECTOR}:bind"
    await client._send(
        "ConnectorPack",
        {
            "op": {
                "op": "bind",
                "request": {
                    "context": context.model_dump(mode="json"),
                    "connector": CONNECTOR,
                    "importer": IMPORTER,
                },
            }
        },
        None,
        idempotency_key=key,
    )


async def _import_served(client: Any, pack: Any) -> Any:
    """The served ConnectorPack.Import through the SDK sink."""
    from medulla.generated._shared import (
        AgentLibraryMutationContext,
        McpCatalogSnapshotBinding,
    )
    from scion_sdk.sinks.medulla import MedullaSink

    zero_digest = "0" * 64

    async def authority(_connector: str) -> Any:
        """One deterministic loopback authority for the import."""
        catalog = McpCatalogSnapshotBinding(
            authorization_scope_digest=zero_digest,
            catalog_generation=1,
            child_connection_generation=1,
            configuration_revision=1,
            snapshot_digest=zero_digest,
        )
        context = AgentLibraryMutationContext(
            actor_scope="phase4:content-import",
            attempt_nonce=zero_digest,
            caller_principal=PRINCIPAL,
            created_at_ms=0,
            idempotency_key="phase4:content-import",
            policy_decision_id="phase4:policy-decision",
            policy_digest=zero_digest,
            policy_revision="phase4:v1",
            principal=PRINCIPAL,
            purpose_id="phase4:content-import",
            request_id=1,
            tenant_id=TENANT,
        )
        if not bound:
            await _bind_importer(client, context)
            bound.append(True)
        return catalog, context

    bound: list[bool] = []
    sink = MedullaSink(client, pack_import_authority=authority)
    return await sink.import_pack(pack)


async def projected_graph(client: Any) -> str:
    """The graph the engine projects the imported pack into, once applied."""
    from medulla import ConnectorPackClient

    packs = ConnectorPackClient(client)
    while True:
        status = await packs.status(tenant_id=TENANT, connector=CONNECTOR)
        state = status.projection
        assert state.projection != "failed", state
        if state.projection == "applied":
            return state.graph
        await asyncio.sleep(0.05)


async def class_queries(client: Any, socket_path: Path) -> dict[str, set[str]]:
    """The subclasses of each core class, read from the pack's projected graph."""
    from medulla.client import MedullaClient

    graph = await projected_graph(client)
    reader = await MedullaClient.connect(
        socket_path=str(socket_path),
        auth_secret=_SECRET,
        graph_name=graph,
        verified_context=_verified_context(["connector"], ["*"]),
    )
    try:
        found = {}
        for parent, _child in CLASS_QUERIES:
            result = await reader.rdf.sparql(
                "PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n"
                f"SELECT DISTINCT ?child WHERE {{ ?child rdfs:subClassOf <{CORE}{parent}> }}"
            )
            column = result.vars.index("child")
            found[parent] = {
                row[column].value.strip("<>")
                for row in result.rows
                if row[column] is not None
            }
        return found
    finally:
        await reader.close()


@pytest.mark.spec("CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1")
async def test_pack_imports_without_orphans_and_class_query_reaches_subclasses(
    loopback_engine,
    connector_content_pack,
) -> None:
    """T-008: the receipt holds no ontology warning; the class queries reach the subclasses."""
    engine, engine_socket = loopback_engine
    pack = connector_content_pack

    # The pack holds the core ontology, one app ontology per declared app,
    # the two authored workflow ontology modules, the app and workflow
    # skills and the prompts of the packaged content.
    import craft_suite_api
    from craft_suite_api.upstreams import APPS

    root = Path(list(craft_suite_api.__path__)[0])
    skill_count = len(list(root.joinpath("skills").glob("*/SKILL.md")))
    prompt_count = len(list(root.joinpath("prompts").glob("*.json")))
    kinds = Counter(entry.kind.value for entry in pack.archive.entries)
    workflow_modules = {"artcraft-workflows.ttl", "artcraft-workflows-vocabulary.ttl"}
    # The core pack ontology, one per app, the workflow modules and the
    # served surface-contract module the SDK renders from the declarations.
    assert kinds["ontology"] == 1 + len(APPS) + len(workflow_modules) + 1
    assert kinds["skill"] == skill_count
    assert kinds["prompt"] == prompt_count

    result = await _import_served(engine, pack)

    # The import lands with a receipt binding this connector, and the
    # receipt holds no ontology warning (no ONTOLOGY_ORPHAN).
    from medulla.generated.connector_pack import PackImportResultImported

    assert isinstance(result, PackImportResultImported)
    receipt = result.receipt
    assert receipt.connector == CONNECTOR
    assert receipt.tenant_id == TENANT
    assert not [
        warning
        for warning in receipt.warnings
        if warning.code.value.startswith("ONTOLOGY")
    ]

    # The class queries over the pack's projected graph reach the new
    # subclasses. The engine projects the committed pack into its own graph
    # after the import, so the query waits for that projection.
    rows_by_parent = await class_queries(engine, engine_socket)
    for parent, child in CLASS_QUERIES:
        assert f"{KG}{child}" in rows_by_parent[parent]
