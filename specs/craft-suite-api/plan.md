# CONN-CRAFT-SUITE-API — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

The connector serves every backend API operation as one typed tool. The backend publishes an API description and no MCP server, so the framework's OpenAPI provider generates the tools from a pinned, normalized copy of that description: no operation is written by hand. A governance middleware on the mounted sub-server refuses calls with typed results, confirms writes and audits them. The SDK owns HTTP, credential references, TLS and confirmation. Ingestion is unavailable in this version. The [architecture page](../../docs/architecture.md) shows the active request path. Research: [research.md](research.md).

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: one read in under one second, excluding backend latency (R009)
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 9 rows; 268 backend operations

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.
- Hard cutover: pass. The hand-reviewed nine-operation contract and its runtime are removed in the same change.

## Project Structure

```text
craft_suite_api/api_spec/backend.openapi.json  pinned published description (package data)
craft_suite_api/api_spec/backend.source.json  url, sha256, licence note (package data)
craft_suite_api/backend_spec.py  pin check and in-memory repair at first use
craft_suite_api/backend.py  new
craft_suite_api/auth.py  existing
craft_suite_api/mcp/__init__.py  existing
craft_suite_api/mcp_server.py  existing
pyproject.toml  existing
```

## Phase 0: Research

See [research.md](research.md): the operation counts, the licences, the absence of a backend MCP server and the defects in the published description.

## Phase 1: Design

- **Owner:** This connector owns the backend tools and the corrections of their description; the SDK owns the approval and the mask.
- **Cohesion:** Every correction of a published fault lives in `craft_suite_api/backend_corrections.py`; the decision about a call stays apart in `craft_suite_api/backend_governance.py`.
- **Dependency direction:** `backend_spec.py` imports the corrections, and the corrections import nothing of the package.
- **Interface depth:** none: each correction is one plain function that `normalize` calls.
- **Special cases:** One rule compares the address with its described parameters, so no operation is named for its fault.
- **State:** none: a correction is a pure function of the pinned document.
- **Environment:** none: a correction does not vary by deployment.

### Implementation units

- `craft_suite_api/backend_spec.py`: sha256 check and deterministic in-memory repair of the description.
- `craft_suite_api/backend_corrections.py`: the one place for what the publisher describes wrongly.
- `craft_suite_api/backend.py`: the provider, the name map, the governance middleware and the audit log.
- `craft_suite_api/auth.py`: the governed async client, the credential reference and the response bound.
- `craft_suite_api/mcp/__init__.py`: the one registrar that mounts the backend sub-server.

### Interfaces and live integration path

`craft_suite_api/mcp_server.py` exposes `build_server` and the console entry point.
`register_backend_tools` builds the client and mounts `build_backend_server` under the `craft_suite` namespace.
`BackendGovernance.on_call_tool` decides every call before the provider sends it.
Graph ingestion is withheld until a tenant/source-scoped mapping and complete receipt contract have been reviewed.

### Content and contracts

The server serves package prompts, skills, ontology, and `connector_manifest.yml` through native MCP primitives.
The pinned description ships as package data and is repaired at first use; nothing generated is committed.

### Dependencies and decisions

- Decision: generate from the description with the framework's OpenAPI provider. The backend has no MCP server to mount. Hand-written tools would duplicate the description.
- Decision: repair the description at build time, deterministically, and keep the pinned original byte for byte. A new upstream copy is a new sha256 and a regenerated file.
- Decision: govern on a mounted sub-server, so the middleware never sees app upstream calls.
- Decision: every non-GET operation is a write. Generation, upload, account and moderation are classes of write that the refusal and the audit record name.
- Decision: the former nine reviewed reads remain as generated tools with the same names, and nothing else of the reviewed contract is kept.

### Quality and release gates

Run `python scripts/check_connector_contract.py . --package craft_suite_api`.
Run `python scripts/generate_backend_tools.py --check` and `python -m pytest tests -q`.
Run the pinned pre-commit and pre-push gates with the approved scanner toolchain.
Source tests do not authorize release, deployment, or external effects.

### Risks and alternatives

- Writes are proven against a fake transport. Live writes need the operator switch and a credential.
- A future upstream description can add or rename operations. The coverage test counts against the generated document, so a regeneration moves both.

### Adoption of scion-sdk 0.10.0 (CONN-CRAFT-SUITE-API-R010)

- Owner. This repository, the import lines named in `CONN-CRAFT-SUITE-API-R010`. The paths belong to scion-sdk.
- Cohesion. The import edits, the pin and the lock change together and sit in one change.
- Dependency direction. The connector imports public modules of the SDK units; no import points to a private module.
- Interface depth. The connector uses the public surface only.
- Special cases. None. Every removed path takes the same replacement, with no alias.
- State. None.
- Environment. None. The pin is package metadata, not environment code.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `spec-standard`, `spec-status`, `ruff-format`, `content-drift`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-CRAFT-SUITE-API-R001`: `register_backend_tools` calls `build_client` in `craft_suite_api/auth.py`, which calls `_auth` to turn the credential reference into SDK auth.
2. `CONN-CRAFT-SUITE-API-R002`: every backend request goes through the client from `build_client`, bounded by `_check_origin`, the SDK transport and `bound_response`.
3. `CONN-CRAFT-SUITE-API-R003`: the `scion_sdk.connector` entry point calls `get_mcp_instance`, the SDK `build_server` and `register_backend_tools`, which mounts `build_backend_server`.
4. `CONN-CRAFT-SUITE-API-R004`: the SDK `build_server` serves the packaged `skills/`, `ontology/` and `prompts/` directories with no content argument.
5. `CONN-CRAFT-SUITE-API-R005`: no tool or entry point reaches an ingestion path, because `craft_suite_api.kg_ingest` and `craft_suite_api.api` are absent from the package.
6. `CONN-CRAFT-SUITE-API-R006`: a write call reaches `BackendGovernance._write`, which calls the SDK `guard_destructive` before the request is sent.
7. `CONN-CRAFT-SUITE-API-R007`: `build_backend_server` passes the description `served_document` repairs from the pinned source and `tool_names` to the OpenAPI provider.
8. `CONN-CRAFT-SUITE-API-R008`: `BackendGovernance.on_call_tool` refuses, confirms, decodes upload parts and audits.
9. `CONN-CRAFT-SUITE-API-R009`: a read passes `on_call_tool` untouched and the provider sends it once.
10. `CONN-CRAFT-SUITE-API-R014`: `normalize` calls `name_address_parameters` for each operation of the pinned description.
11. `CONN-CRAFT-SUITE-API-R015`: `normalize` calls `withhold_from_description`, and `on_call_tool` calls `withhold_from_answer`.
12. `CONN-CRAFT-SUITE-API-R016`: the SDK `build_server` reads `PLAIN_TYPES` and `PLAIN_FIELDS` of `connector_contracts` for its mask.
13. `CONN-CRAFT-SUITE-API-R017`: the SDK reads `PLAIN_WRITES`, `CONSEQUENCES` and `SENSITIVE` of `connector_contracts` for its gate, and `_write` reads `GENERATION_WRITES`.

## Cross-repo seams

none
