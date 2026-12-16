# CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R001 Default content.
- [ ] T002 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R002 Replace the stub ontology with the core pack classes.
- [ ] T003 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003 Generate one ontology file per app.
- [ ] T004 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004 Generate one skill per app.
- [ ] T005 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005 Generate prompt packs per functionality.
- [ ] T006 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006 Content generator and tool snapshots.
- [ ] T007 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007 Drift gate for generated content.
- [ ] T008 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008 Hot-path proof: the packaged content imports cleanly and answers a class query.
- [ ] T009 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009 Proven business workflows as skills, agent prompts and ontology contracts.
- [ ] T010 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010 The component lifecycle is described in the ontology by reuse (rollup).
- [ ] T011 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1 Apps and the backend point at the SDK lifecycle classes and declare none.
- [ ] T012 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.2 Skills and prompts state how to read an app that is not ready.
- [x] T013 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011 Pack extends only the core ontology.
- [x] T014 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012 The connector declares its whole surface.
- [x] T015 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1 Split the surface declarations into focused modules under `surface/`; the five tuples keep their order and content and the command-tool generator writes its blocks as whole generated modules.
- [ ] T016 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T017 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T018 [US1] CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
