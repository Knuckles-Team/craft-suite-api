# CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.business.craft-suite-api — craft-suite-api

Owner: craft-suite-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R073`, `SCION-CONNECTOR-CONTROL-R022`, `MEDULLA-TYPED-PACKS-R071.2`, `MEDULLA-TYPED-PACKS-R102.3`, `MEDULLA-TYPED-PACKS-R105`, `CONN-CRAFT-SUITE-API-APPS-R002`.

## Purpose and user stories

The `craft-suite-api` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own. The content covers the whole ArtCraft suite: one ontology file, one skill and a set of prompts for each app.

## User Scenarios & Testing

### User Story 1 - Find the skill for an app (Priority: P1)

An agent lists the server's resources and reads the skill of one app before it activates the app.

**Acceptance Scenarios**:

1. **Given** the default server, **When** the client lists `skill://` resources, **Then** it sees one skill for each of the nineteen apps (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`).
2. **Given** a skill, **When** the agent reads its tool table, **Then** every tool is named `<app>_<tool>` and exists in the app snapshot (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`).

### User Story 2 - Ask the graph about apps and use cases (Priority: P2)

A graph user asks which apps exist and which use cases each app supports.

**Acceptance Scenarios**:

1. **Given** the imported pack, **When** the user queries the class `:Application`, **Then** the result includes `:App` (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`).
2. **Given** the imported pack, **When** the user queries the class `:Task`, **Then** the result includes `:UseCase` (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`).

### User Story 3 - Keep content current after an app update (Priority: P3)

A maintainer updates an app and sees what changed.

**Acceptance Scenarios**:

1. **Given** a changed tool schema, **When** the live gate runs, **Then** it names the changed tool (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007`).
2. **Given** an edited generated file, **When** CI runs the offline gate, **Then** it fails with the file name (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007`).
7. **Given** the connector is configured, **When** the behaviour of row `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- A functionality names a tool that the snapshot lacks: generation fails (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005`).
- A snapshot tool belongs to no functionality: the report lists it and the skill table still shows it (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005`).
- An app has a source file and no snapshot: generation fails (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006`).
- If `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` is not met, its proving test fails: pack extends only the core ontology.
- If `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` is not met, its proving test fails: the connector declares its whole surface.

## Requirements

- **FR-001**: Serve packaged content with no wiring. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R001`.
- **FR-002**: Replace the stub with the core pack classes. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R002`.
- **FR-003**: Generate one ontology file for each app. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003`.
- **FR-004**: Generate one skill for each app. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`.
- **FR-005**: Generate prompts for each functionality. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005`.
- **FR-006**: Generate content from live tool snapshots. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006`.
- **FR-007**: Gate generated content against drift. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007`.
- **FR-008**: Prove the pack imports cleanly. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`.
- **FR-009**: Ship the proven business workflows as skills, agent prompts and ontology contracts. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009`.
- **FR-010**: The component lifecycle is described in the ontology by reuse (rollup). Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.2`.
- **FR-011**: Pack extends only the core ontology. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011`.
- **FR-012**: The connector declares its whole surface. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012`.

## Success Criteria

- **SC-001**: Nineteen app skills and nineteen app ontology files exist. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`.
- **SC-002**: The pack import reports no orphan class. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`.
- **SC-004**: Every packaged ontology class reaches `bfo:Entity` through the core, and every agent prompt names only skills and tools its ontology links. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009`.
- **SC-003**: Two generator runs give identical bytes. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006`.
- **SC-011**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011`.
- **SC-012**: The surface check of the SDK finds no gap. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012`.

## Assumptions

- The app command-line programs list their tools through `mcp`. Only a host with them runs `--refresh`.
- The engine rows `MEDULLA-TYPED-PACKS-R071.2`, `MEDULLA-TYPED-PACKS-R102.3` and `MEDULLA-TYPED-PACKS-R105` already cover how a pack ontology joins the core, so this spec adds no engine row.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). The upstream registry rows are in `CONN-CRAFT-SUITE-API-APPS`. Out of scope: engine ontology composition.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-009 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-009 | [test-spec.md](test-spec.md) |
| FR-010 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.2` | [plan.md](plan.md) | T-010 | [test-spec.md](test-spec.md) |
| FR-011 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-013 | [test-spec.md](test-spec.md) |
| FR-012 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` | [plan.md](plan.md) | T-014 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The onboarding video family follows the fleet's shared video pattern: every connector commits its own narration source and digest record, the explainer-video production skill renders it offline, and the hosting rule owned in pipelines publishes it as a release asset. The competency questions below answer the family's own surface; no cross-connector join enters the source.

### CQ-1 What does the connector video state?

- Join keys: none — the narration source joins no ontology classes; the scene content digest is the family's only identity.
- OWL: none — the family declares no properties and enters no vocabulary; the words are prose, not triples.
- SHACL: none — no shapes are declared; the bound test holds the JSON shape and the sentence ceilings instead.
- UQL: none — no graph queries exist; the surface is the README embed and the release asset.
- Source: `docs/video/script.json` — one sentence per beat; every sentence echoes a beat of this repository's README and the bound test proves the grounding.

### CQ-2 Where does the video publish and who hosts it?

- Join keys: none — publication joins no classes; the release asset URL is the stable identity.
- OWL: none — the hosting rule declares no ontology; it is a publication policy.
- SHACL: none — the release procedure gates the assets, not a graph; the bound test holds the embed vectors.
- UQL: none — no graph queries exist; consumers read the README link.
- Hosting rule: pipelines' video hosting rule (cited in prose above) — the video publishes as a release asset of the dedicated immutable `video-<version>` release; the Pages deploy carries zero video bytes.

### CQ-3 When does the video re-render?

- Join keys: none — the re-render rule keys on the scene content digest alone.
- OWL: none — the digest is a hash of the committed JSON, not an ontology record.
- SHACL: none — the digest check in the bound test is the only shape the record holds.
- UQL: none — no graph queries exist; the suite reads the record directly.
- Digest: the scene content digest recorded in `docs/video/digest.json` is the SHA-256 of the canonical JSON of the two scene sources, hashed in name order.

Cross-repo ID: PIPE-PAGES-R071 (pipelines' video hosting rule — the release-asset publication of CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015; it resolves against pipelines' main when its hosting PR merges).
