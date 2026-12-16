# CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R002` | `tests/test_artcraft_ontology.py::test_pack_classes_extend_core_and_import_nothing` | Three classes exist. Each reaches a core class. The file holds no `owl:imports` line and no stub class. |
| T-003 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003` | `tests/test_app_ontology_render.py::test_each_app_file_extends_core_and_unknown_parent_refuses` | Nineteen files are produced, one per declared app. Every class reaches a core class. A class with another parent fails with `CONTENT_PARENT_UNKNOWN`. |
| T-004 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004` | `tests/test_app_skill_render.py::test_skill_lists_every_snapshot_tool_and_refuses_unknown_tool` | Each skill table holds every snapshot tool once. A tool name missing from the snapshot fails with `CONTENT_SKILL_TOOL_UNKNOWN`. |
| T-005 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005` | `tests/test_app_prompt_render.py::test_prompt_per_functionality_names_only_snapshot_tools` | One prompt exists for each functionality. Each prompt holds `requires_namespace`. An unknown tool fails with `CONTENT_PROMPT_TOOL_UNKNOWN`. |
| T-006 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006` | `tests/test_generate_app_content.py::test_write_is_deterministic_and_missing_snapshot_refuses` | Two `--write` runs give identical bytes. An app without a snapshot fails with `CONTENT_SNAPSHOT_MISSING`. |
| T-007 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007` | `tests/test_content_drift_gate.py::test_offline_gate_flags_edited_file_and_live_gate_flags_stale_snapshot` | An edited generated file fails with `CONTENT_DRIFT`. A fixture CLI with one changed schema fails the live gate with `CONTENT_SNAPSHOT_STALE`. |
| T-008 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008` | `tests/test_pack_import_served.py::test_pack_imports_without_orphans_and_class_query_reaches_subclasses` | The receipt holds no ontology warning. The two class queries return the new subclasses. |
| T-009 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009` | `tests/test_workflow_content.py::test_every_packaged_class_rolls_up_to_core_without_importing_it` | No packaged module imports the core; every packaged class reaches `bfo:Entity` through the installed core modules; each workflow has an ordered contract, one skill walking its tools in order and a data location; each agent prompt is a system prompt with all seven sections and lists exactly the skills and tools the ontology links. |
| T-010 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010` | `tests/test_workflow_content.py::test_every_packaged_class_rolls_up_to_core_without_importing_it` (planned) | Every packaged class rolls up and the pack declares no lifecycle class. |
| T-011 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1` | `tests/test_workflow_content.py::test_pack_declares_no_lifecycle_state_classes_of_its_own` (planned) | The pack reuses the SDK classes. |
| T-012 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.2` | `tests/test_workflow_content.py::test_every_app_skill_states_the_not_ready_refusals_and_retry` (planned) | Every skill names the refusals and the retry. |
| T-013 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-014 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` | `tests/test_connector_surface.py::test_the_served_surface_is_complete` | The SDK surface check finds no gap. |
| T-015 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-016 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-017 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-018 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-019 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-020 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Row test entries

- `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1`: `tests/test_connector_surface.py::test_the_served_surface_is_complete` must observe `surface_check` still finding no gap after the split, and `::test_every_command_tool_a_prompt_names_is_declared` the generated command declarations in their own modules.
- `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static; the generator rewrites them deterministically | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` | n/a: the split adds no authorization boundary | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` |
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013` | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015` | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
