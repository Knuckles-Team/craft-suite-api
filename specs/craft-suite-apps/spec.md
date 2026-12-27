# CONN-CRAFT-SUITE-API-APPS — ArtCraft suite upstream registry

Part: conn.business.craft-suite-api — craft-suite-api

Owner: craft-suite-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R914`, `ARBORA-FLEET-R059`, `ARBORA-FLEET-R060`, `ARBORA-FLEET-R061`, `CONN-CRAFT-SUITE-API-R003`.

## Purpose and user stories

The `craft-suite-api` server becomes the one MCP facade for the whole ArtCraft suite. Tier 1 is the existing backend connector. Tier 2 proxies the `mcp` server of each app command-line program through the SDK upstream registry. This spec owns the ArtCraft-specific part: which apps, which roots, which deployment modes and which acceptance gates.

## Why a new spec

Search: `git grep -n "upstream\|<app>-cli\|bridge\|stdio" -- specs` in this repository, and a read of `CONN-CRAFT-SUITE-API` and `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT`. The first owns the nine backend reads only. The second owns the packaged content only. No spec owns the per-app upstream declarations, the deployment modes or the phase gates. The generic registry is an SDK capability and lives in `SCION-CONNECTOR-CONTROL-R914`. This spec holds no registry code.

## User Scenarios & Testing

### User Story 1 - Use several apps through one server (Priority: P1)

An agent author connects to one server and works with photo, document and model files without wiring each app.

**Acceptance Scenarios**:

1. **Given** the facade has started with no activation, **When** the agent lists tools, **Then** it sees the backend and registry tools only (`CONN-CRAFT-SUITE-API-APPS-R007`).
2. **Given** a session, **When** it activates one app, **Then** the tools of that app appear as `<app>_<tool>` (`CONN-CRAFT-SUITE-API-APPS-R009`).

### User Story 2 - Run apps locally, remotely or on a desktop session (Priority: P2)

An operator picks the deployment mode for each app without changing code.

**Acceptance Scenarios**:

1. **Given** an overlay file for a remote app, **When** the server starts, **Then** that app is reached over HTTP and the others stay local (`CONN-CRAFT-SUITE-API-APPS-R005`).
2. **Given** a bridge overlay with a non-loopback address, **When** the server starts, **Then** it refuses (`CONN-CRAFT-SUITE-API-APPS-R006`).

### User Story 3 - Load one app at a time behind the gateway (Priority: P3)

A gateway user loads and unloads one app as a group.

**Acceptance Scenarios**:

1. **Given** the facade is registered once, **When** the user loads the group `photocraft`, **Then** only photocraft tools load (`CONN-CRAFT-SUITE-API-APPS-R008`).

### User Story 4 - Get app outputs where they are needed (Priority: P1)

An operator runs an app tool through the gateway. The output appears in the file share folder of that app and day, and in the object store. The caller gets a link.

**Acceptance Scenarios**:

1. **Given** the two sinks of the example, **When** a photocraft tool saves `out.png`, **Then** the file share holds `ArtCraft/photocraft/<date>/<run>/out.png`.
2. **Given** an input `exchange://files/in/a.png`, **When** the app opens it, **Then** the app reads the staged copy.

### Edge Cases

- An app command-line program is missing from `PATH`: only that app is `unavailable` (`CONN-CRAFT-SUITE-API-APPS-R004`).
- The Tier 1 backend is not configured: the server starts and Tier 1 calls refuse with a typed code (`CONN-CRAFT-SUITE-API-APPS-R001`).
- Roots are unset: every app gets no root flag and so no file access (`CONN-CRAFT-SUITE-API-APPS-R002`).
- An app update changes its tool list: the drift gate reports it (`CONN-CRAFT-SUITE-API-APPS-R011`).
- No exchange settings are present: the binding is inert, and app calls behave as before (`CONN-CRAFT-SUITE-API-APPS-R013`).
- An optional sink fails: the call succeeds and the result records the failure code (`CONN-CRAFT-SUITE-API-APPS-R014`).

## Requirements

- **FR-001**: The backend tier degrades when unconfigured. Rows: `CONN-CRAFT-SUITE-API-APPS-R001`, `CONN-CRAFT-SUITE-API-APPS-R001.1`.
- **FR-002**: Declare every app upstream with fail-closed roots and per-app consent flags. Rows: `CONN-CRAFT-SUITE-API-APPS-R002`, `CONN-CRAFT-SUITE-API-APPS-R021`.
- **FR-003**: Probe the app command-line programs for MCP support. Rows: `CONN-CRAFT-SUITE-API-APPS-R003`.
- **FR-004**: Support local, remote and bridge deployment. Rows: `CONN-CRAFT-SUITE-API-APPS-R004`, `CONN-CRAFT-SUITE-API-APPS-R005`, `CONN-CRAFT-SUITE-API-APPS-R006`.
- **FR-005**: Keep app tools out of the initial list. Rows: `CONN-CRAFT-SUITE-API-APPS-R007`.
- **FR-006**: Register the facade once and load one app at a time. Rows: `CONN-CRAFT-SUITE-API-APPS-R008`.
- **FR-008**: Exchange app inputs and outputs with configured sinks. Rows: `CONN-CRAFT-SUITE-API-APPS-R013`, `CONN-CRAFT-SUITE-API-APPS-R014`, `CONN-CRAFT-SUITE-API-APPS-R015`, `CONN-CRAFT-SUITE-API-APPS-R016`.
- **FR-009**: Serve every app engine command as its own tool. Rows: `CONN-CRAFT-SUITE-API-APPS-R017`.
- **FR-010**: Start gracefully: each app warms on its own and calls to a warming app wait or refuse retryably, and each component's readiness is a lifecycle state of the connector's one machine. Rows: `CONN-CRAFT-SUITE-API-APPS-R018`, `CONN-CRAFT-SUITE-API-APPS-R018.1`, `CONN-CRAFT-SUITE-API-APPS-R018.2`, `CONN-CRAFT-SUITE-API-APPS-R018.3`, `CONN-CRAFT-SUITE-API-APPS-R018.4`, `CONN-CRAFT-SUITE-API-APPS-R018.5`.
- **FR-011**: Type every command tool's parameters the apps document. Rows: `CONN-CRAFT-SUITE-API-APPS-R019`.
- **FR-012**: Run command tools through the artifact exchange and await their background jobs. Rows: `CONN-CRAFT-SUITE-API-APPS-R020`.
- **FR-013**: Refuse a dry run that the called command does not document. Rows: `CONN-CRAFT-SUITE-API-APPS-R025`.
- **FR-014**: State the effect of each app tool from the documentation of its app. Rows: `CONN-CRAFT-SUITE-API-APPS-R026`.
- **FR-007**: Pass four phased acceptance gates. Rows: `CONN-CRAFT-SUITE-API-APPS-R009`, `CONN-CRAFT-SUITE-API-APPS-R010`, `CONN-CRAFT-SUITE-API-APPS-R011`, `CONN-CRAFT-SUITE-API-APPS-R012`.

## Success Criteria

- **SC-001**: The first tool list holds the backend and registry tools and no app tool. Rows: `CONN-CRAFT-SUITE-API-APPS-R007`.
- **SC-002**: With roots unset, no root flag reaches any app process. Rows: `CONN-CRAFT-SUITE-API-APPS-R002`.
- **SC-003**: One failing app leaves the other apps callable. Rows: `CONN-CRAFT-SUITE-API-APPS-R010`.
- **SC-004**: Loading one group loads only that app. Rows: `CONN-CRAFT-SUITE-API-APPS-R008`.
- **SC-006**: A fresh pod answers `/health` at once, and every app's command tools are served once `/ready` is 200; a call to a warming app never fails with a transport error. Rows: `CONN-CRAFT-SUITE-API-APPS-R018`.
- **SC-005**: One app call with an exchange input lands its output in both sinks. Rows: `CONN-CRAFT-SUITE-API-APPS-R015`.

## Assumptions

- The app command-line programs expose `mcp` as probed in the image: all nineteen do; the probe finds any new vendor app on update.
- The SDK registry rows (`SCION-CONNECTOR-CONTROL-R914`) land before the rows here that depend on them.
- The remote topology is supplied by the operator. This repository ships no host names.

## Cross-connector use cases

The files the apps publish and the people in their mailboxes also exist in the systems other fleet connectors serve. These questions state the joins this connector is designed for. The connector does not write the link keys yet.

### CQ-1 Which files published to an exchange sink are still in the object store, and which workflow made them?

- Join keys: object:{bucket}/{key} from the published location of the output; the objectstore-mcp object carries the same key
- OWL: MarketingAsset subClassOf core:CreativeWork; ExchangeSink subClassOf core:StorageContainer; MarketingAsset hasLinkKey LinkKey; the object of objectstore-mcp hasLinkKey LinkKey
- SHACL: every published output carries exactly one hasLinkKey whose key starts with object:
- UQL: SELECT ?asset ?object WHERE { ?asset a :MarketingAsset ; core:hasLinkKey ?k . ?object core:hasLinkKey ?k . FILTER(?asset != ?object) }

### CQ-2 Which correspondents of a mailbox are customers in twenty-mcp or users in keycloak-agent?

- Join keys: email:{address} from the message or contact address, lower-case; the person record of twenty-mcp and the user of keycloak-agent carry the same key
- OWL: Mailbox subClassOf core:Document; Mailbox mentions LinkKey; the person and the user hasLinkKey LinkKey
- SHACL: every email key is lower-case and holds exactly one @
- UQL: SELECT ?mailbox ?person WHERE { ?mailbox a mailcraft:Mailbox ; core:mentions ?k . ?person core:hasLinkKey ?k }

### CQ-3 Which promotional videos and photos made here were posted through postiz-agent?

- Join keys: object:{bucket}/{key} of the published output; the media reference of the postiz-agent post carries the same key
- OWL: PromoVideo subClassOf core:Video; ProductPhoto subClassOf core:Photo; both hasLinkKey LinkKey; the post references LinkKey
- SHACL: a post references at least one object key for each media file it carries
- UQL: SELECT ?post ?video WHERE { ?video a :PromoVideo ; core:hasLinkKey ?k . ?post core:references ?k }

## Overlap check

The search `git grep -n -iE "dry.?run" -- specs` found no other row about a dry run. `CONN-CRAFT-SUITE-API-APPS-R017` owns the effects of the command tools and stays as it is; `CONN-CRAFT-SUITE-API-APPS-R025` owns the dry-run arguments.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the registry code, the pool, the health report and the drift check (all in the SDK), and the group load rows (in the gateway).

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-CRAFT-SUITE-API-APPS-R001`, `CONN-CRAFT-SUITE-API-APPS-R001.1` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-CRAFT-SUITE-API-APPS-R002`, `CONN-CRAFT-SUITE-API-APPS-R021` | [plan.md](plan.md) | T-002, T-021 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-CRAFT-SUITE-API-APPS-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-CRAFT-SUITE-API-APPS-R004`, `CONN-CRAFT-SUITE-API-APPS-R005`, `CONN-CRAFT-SUITE-API-APPS-R006` | [plan.md](plan.md) | T-004 to T-006 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-CRAFT-SUITE-API-APPS-R007` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-CRAFT-SUITE-API-APPS-R008` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-CRAFT-SUITE-API-APPS-R013` to `CONN-CRAFT-SUITE-API-APPS-R016` | [plan.md](plan.md) | T-013 to T-016 | [test-spec.md](test-spec.md) |
| FR-009 | `CONN-CRAFT-SUITE-API-APPS-R017` | [plan.md](plan.md) | T-017 | [test-spec.md](test-spec.md) |
| FR-010 | `CONN-CRAFT-SUITE-API-APPS-R018`, `CONN-CRAFT-SUITE-API-APPS-R018.1`, `CONN-CRAFT-SUITE-API-APPS-R018.2`, `CONN-CRAFT-SUITE-API-APPS-R018.3`, `CONN-CRAFT-SUITE-API-APPS-R018.4`, `CONN-CRAFT-SUITE-API-APPS-R018.5` | [plan.md](plan.md) | T-018 | [test-spec.md](test-spec.md) |
| FR-011 | `CONN-CRAFT-SUITE-API-APPS-R019` | [plan.md](plan.md) | T-019 | [test-spec.md](test-spec.md) |
| FR-012 | `CONN-CRAFT-SUITE-API-APPS-R020` | [plan.md](plan.md) | T-020 | [test-spec.md](test-spec.md) |
| FR-013 | `CONN-CRAFT-SUITE-API-APPS-R025` | [plan.md](plan.md) | T029 | [test-spec.md](test-spec.md) |
| FR-014 | `CONN-CRAFT-SUITE-API-APPS-R026` | [plan.md](plan.md) | T030 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-CRAFT-SUITE-API-APPS-R009` to `CONN-CRAFT-SUITE-API-APPS-R012` | [plan.md](plan.md) | T-009 to T-012 | [test-spec.md](test-spec.md) |
