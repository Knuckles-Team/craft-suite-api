# CONN-CRAFT-SUITE-API-APPS — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

The connector declares nineteen upstreams and the SDK registry serves them. This plan covers the ArtCraft declarations, the root settings, the deployment overlays, the probe and the four acceptance gates. The registry, the pool, the health report and the drift check are SDK rows (`SCION-CONNECTOR-CONTROL-R914`). The gateway group load is an Arbora row (`ARBORA-FLEET-R061`).

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk with the `mcp` extra, which pins the MCP framework
- **Storage**: N/A; the connector stores nothing, and generated content is committed files
- **Testing**: pytest with fixture app command-line programs; a live smoke is opt-in
- **Target Platform**: Linux containers and developer hosts that carry the app command-line programs
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: the SDK owns the registry, the lifecycle and the drift check; the connector reimplements none of them
- **Scale/Scope**: 19 upstream declarations

## Constitution Check

- One owner per concept: pass. The SDK owns the registry. This connector owns the ArtCraft declarations only.
- Extend before you create: pass. The Tier 1 rows and the content rows stay in their specs; this spec holds the upstream rows no spec owns.
- Connectors depend on the SDK and are called through the gateway: pass.
- No ratchets: pass. The rows add no suppression and no baseline.
- Complete rows: pass. Every row holds a caller chain, a shape and a test reference.

## Project Structure

```text
craft_suite_api/upstreams.py          new       nineteen UpstreamDecl values
craft_suite_api/__init__.py           existing  Connector(upstreams=UPSTREAMS)
craft_suite_api/error_authority.py    existing  gains BackendNotConfigured
craft_suite_api/auth.py               existing  get_client raises it
scripts/probe_app_clis.py             new       craft-suite-probe
docs/remote-upstreams.example.toml    new       remote overlay example
docs/bridge-upstreams.example.toml    new       bridge overlay example
docs/tool-budget.md                   new       activation steps
docs/fleet-deployment.md              new       gateway settings
tests/fixtures/fake_app_cli.py        new       fixture app command-line program
docs/exchange.example.json            new       two exchange sinks (R014)
tests/test_artifact_exchange.py       new       R013 to R016 proofs
craft_suite_api/app_commands.py       new       R017 one tool per app engine command
tests/test_app_commands.py            new       R017 proofs
tests/test_app_warmup.py              new       R018 proofs (per-app warm-up, refusals, readiness)
tests/test_typed_command_schemas.py   new       R019 proofs (typed schemas from prose)
tests/test_command_tool_exchange.py   new       R020 proofs (exchange and job wait in command tools)
```

## Phase 0: Research

Unknowns settled in [research.md](research.md):

- Which apps expose `mcp`, and how a tool list of about 400 tools reaches a model.
- How a destructive app call asks for confirmation.
- How a desktop session is reached.

## Phase 1: Design

### Existing system and reuse

Tier 1 is the generated backend connector. The SDK registry owns the proxy, the namespace, the activation tools, the stdio pool, the health report, the elicitation pass-through and the drift check. This connector adds data, not mechanisms.

### Decisions

Namespacing: `<app>_<tool>`, one lowercase alphanumeric word for the app. The names `execute`, `save`, `export` and `screenshot` occur in several apps, so the prefix is required.

Activation default: `lazy` for a direct client, so the first list holds the backend and registry tools only. A deployment behind the gateway sets `SCION_UPSTREAM_ACTIVATION=active`, and the gateway load controls exposure.

Roots: unset means deny. The read and write settings are separate, and the write roots never default to the read roots.

Lifecycle: pooled stdio children, owned by the SDK (`SCION-CONNECTOR-CONTROL-R914.8`). The connector sets no lifecycle knob.

Remote and bridge modes: operator overlays only. The repository ships examples with placeholder values.

### Design answers

- Owner: This repository declares the upstreams, the dispatch and the content. The registry, the pool, the lifecycle machine and the drift check are `scion-sdk` (`SCION-CONNECTOR-CONTROL-R914`, `R917`); group load is arbora (`ARBORA-FLEET-R061`).
- Cohesion: one file per concern — `upstreams.py` (declarations), `app_commands.py` (dispatch, command tools, warm-up), `probe.py` (suite discovery), `content_gen` (the content tier). Each is one unit the connector imports.
- Dependency direction: `craft_suite_api` depends on `scion_sdk` (registry, lifecycle, exchange) and never the reverse; the app CLIs are external processes reached over stdio, not imported.
- Interface depth: the direct client sees thirteen tools (nine Tier 1 reads plus four registry tools); namespaced app tools appear only after activation, and command tools warm per app.
- Special cases: `craft-anything` is served under the hyphen-free namespace `craftanything`; `mailcraft` and `craft-anything` are flagless; `lightcraft` is `generate=False`.
- State: the connector holds no readiness state; the SDK lifecycle machine holds each component's state, which this repository only reads for `/ready` and the refusals.
- Environment: the sandbox roots come from the read/write settings (deny by default); the pool and activation caps come from the SDK settings.

### Artifact exchange (R013 to R016)

The SDK exchange owns staging, inputs, publication, links and lineage. This connector adds one binding per app, one example settings file and one skill paragraph. The output rule fits the apps: each app writes beneath its write root, and a relative path resolves inside it. The SDK rewrites that path into the run's output directory. An absolute path still passes to the app, and the app's roots govern it.

### Acceptance phases

| Phase | Scope | Row |
|---|---|---|
| 1 | Facade MVP with photocraft, wordcraft and solidcraft over stdio | `CONN-CRAFT-SUITE-API-APPS-R009` |
| 2 | All nineteen apps, remote mode, bridge mode, failure isolation | `CONN-CRAFT-SUITE-API-APPS-R010` |
| 3 | Content tier with the drift gate | `CONN-CRAFT-SUITE-API-APPS-R011` |
| 4 | Gateway integration: coverage, group load, pins | `CONN-CRAFT-SUITE-API-APPS-R012` |

### Quality and release gates

Run `pipelines-hook spec-standard`, `pipelines-hook spec-status` and `ste-staged` on the spec directory. Phase gates run offline against fixture programs.

### Readiness by lifecycle (CONN-CRAFT-SUITE-API-APPS-R018.1 to R018.5)

The connector holds no readiness vocabulary. It supplies probe results, and the SDK connector lifecycle machine (`SCION-CONNECTOR-CONTROL-R917`, per upstream `R917.6`) decides the state of the backend and of each of the nineteen upstreams.

Machine. The SDK declares it once. States: `Unconfigured`, `warming`, `Ready`, `Degraded`, `Backoff`, `Stopped` (terminal). The pre-proof state is named `warming` by owner decision. The one transition function is `scion_sdk/connector_lifecycle.py::transition`, owned by scion-sdk. An illegal event raises `LifecycleTransitionRefused` (`LIFECYCLE_TRANSITION_REFUSED`). The state field is `UpstreamStatus.state` (`scion_sdk/mcp/upstreams/model.py`) for an upstream and `RunnerHealth.lifecycle_state` for the backend. The ontology classes live in the SDK pack `scion_sdk/ontology/connector_lifecycle.ttl` and roll up to the medulla core classes; this repository declares none and adds only the `lifecycleState` property (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1`).

| From | Event | To | Probe outcome |
|---|---|---|---|
| Unconfigured | `registry_loaded` | `warming` | app activated, or backend setting present |
| `warming` | `cycle_ok` | Ready | registry settled, or configuration valid |
| `warming` | `cycle_fail(1)` | Degraded | registry unreadable, or configuration invalid |
| Degraded | `cycle_fail(3)` | Backoff | three retries used |
| Degraded | `cycle_ok` | Ready | a retry succeeds |
| Backoff | `cycle_ok` | Ready | a later probe succeeds |
| any but Stopped | `removed` | Stopped | app or backend removed |

Every other pair is refused. An empty backend setting stays `Unconfigured` with code `BACKEND_NOT_CONFIGURED`.

`/ready` answers ready once no component is `warming`. A `Degraded`, `Backoff` or `Unconfigured` component never holds the server unready, and the detail names every component with its lifecycle state.

#### Amendments

- 2026-12-11 (`CONN-CRAFT-SUITE-API-APPS-R018.1`): the row corrected to the code. The machine ships as the connector-local form `craft_suite_api/lifecycle.py` — the same closed state set, edges and refusal code as the SDK machine — and `_tier1_readiness` renders it at `/ready`. The scion-sdk 0.16 `connector_lifecycle` machine is per-connector and carries `CredentialsPending`/`Warming`, a different vocabulary; adopting it as the connector's state store is an SDK-owned step (`SCION-CONNECTOR-CONTROL-R917`), not a deletion in this repository. The named tests are the machine's own: `test_backend_unconfigured_stays_unconfigured` and `test_ready_is_true_once_no_component_is_warming`.

## Phase 2: Task approach

Order the work producer first. The SDK rows `SCION-CONNECTOR-CONTROL-R914.1` to `SCION-CONNECTOR-CONTROL-R914.5` land before `CONN-CRAFT-SUITE-API-APPS-R002`. The gateway row `ARBORA-FLEET-R061` lands before `CONN-CRAFT-SUITE-API-APPS-R008`. The phase gates land last, one after each group of rows.

## Complexity Tracking

none. The constitution check passed.

## Build contract

The change must meet these gate thresholds from the organization constitution table.

- Cyclomatic complexity 10 and cognitive complexity 15 per function (`pipelines_hooks/complexity`).
- Words per sentence 20 (`ste`).
- Clone similarity 0.85 blocking at 40 tokens (`dupehound`).
- KISS limits from `.config/kiss.toml`: 35 statements, 15 locals, 20 calls, 3 positional arguments, 4 indentation levels, 300 lines and 10 functions per file.
- Pre-land fast set: `format`, `hygiene`, `secrets`, `types`, `tests-fast`; post-land set: `spec`, `tests`, `supply-chain`.

Repository commands: `pre-commit run --all-files`, then `uv run pytest tests`. No scanner gaming, no suppression and no duplicate implementation: a row reuses the helper named in its `Shape:` sentence.

## Production caller chain

Entry point: the `scion_sdk.connector` entry point calls `run` and `build_server`, which call `_serve_hooks` (in the `scion-sdk` package, module `scion_sdk._connector_serve`, line 97). `_serve_hooks` calls `attach_upstreams` with `connector.upstreams` from `craft_suite_api/__init__.py`. Tier 1 reaches the backend through `get_client` (`craft_suite_api/auth.py:70`). Obsolete paths to delete: none.

Row `CONN-CRAFT-SUITE-API-APPS-R018.1` to `R018.5`: the `scion_sdk.connector` entry point loads `craft_suite_api:connector`; the SDK supervisor calls `backend_probe` and `app_probe` in `craft_suite_api/probes.py`, feeds the results to `scion_sdk/connector_lifecycle.py::transition` for each component, and `/ready` renders their states. The wiring row is `R018.3` and the hot-path proof row is `R018.4`.

## Cross-repo seams

- Upstream registry: provider `SCION-CONNECTOR-CONTROL-R914`, consumer `CONN-CRAFT-SUITE-API-APPS-R002`; see [contracts/upstream-registry.md](contracts/upstream-registry.md).
- Artifact exchange: provider `SCION-CONNECTOR-CONTROL-R914.13`, consumer `CONN-CRAFT-SUITE-API-APPS-R013`; see [contracts/artifact-exchange.md](contracts/artifact-exchange.md).
- Gateway fleet: provider `ARBORA-FLEET-R061`, consumer `CONN-CRAFT-SUITE-API-APPS-R008`; see [contracts/arbora-fleet.md](contracts/arbora-fleet.md).
