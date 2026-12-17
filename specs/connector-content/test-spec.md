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
| T-015 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | `tests/test_agent_rows.py` | The prompt `anicraft-inspect_document` has exactly one row and the row names only tools the prompt holds. |
| T-016 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015` | `tests/test_agent_rows.py` | The prompt `anicraft-render_frame` has exactly one row and the row names only tools the prompt holds. |
| T-017 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R016` | `tests/test_agent_rows.py` | The prompt `anicraft-run_command` has exactly one row and the row names only tools the prompt holds. |
| T-018 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R017` | `tests/test_agent_rows.py` | The prompt `anicraft-run_script` has exactly one row and the row names only tools the prompt holds. |
| T-019 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R018` | `tests/test_agent_rows.py` | The prompt `artcraft_specialist` has exactly one row and the row names only tools the prompt holds. |
| T-020 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R019` | `tests/test_agent_rows.py` | The prompt `brand-designer` has exactly one row and the row names only tools the prompt holds. |
| T-021 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R020` | `tests/test_agent_rows.py` | The prompt `cadcraft-create_drawing` has exactly one row and the row names only tools the prompt holds. |
| T-022 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R021` | `tests/test_agent_rows.py` | The prompt `cadcraft-query_drawing` has exactly one row and the row names only tools the prompt holds. |
| T-023 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R022` | `tests/test_agent_rows.py` | The prompt `cadcraft-script_drawing` has exactly one row and the row names only tools the prompt holds. |
| T-024 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R023` | `tests/test_agent_rows.py` | The prompt `craft-anything-gather_evidence` has exactly one row and the row names only tools the prompt holds. |
| T-025 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R024` | `tests/test_agent_rows.py` | The prompt `craft-anything-open_investigation` has exactly one row and the row names only tools the prompt holds. |
| T-026 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R025` | `tests/test_agent_rows.py` | The prompt `craft-anything-write_report` has exactly one row and the row names only tools the prompt holds. |
| T-027 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R026` | `tests/test_agent_rows.py` | The prompt `craft-suite-operator` has exactly one row and the row names only tools the prompt holds. |
| T-028 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R027` | `tests/test_agent_rows.py` | The prompt `deckcraft-build_deck` has exactly one row and the row names only tools the prompt holds. |
| T-029 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R028` | `tests/test_agent_rows.py` | The prompt `deckcraft-export_deck` has exactly one row and the row names only tools the prompt holds. |
| T-030 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R029` | `tests/test_agent_rows.py` | The prompt `deckcraft-insert_content` has exactly one row and the row names only tools the prompt holds. |
| T-031 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R030` | `tests/test_agent_rows.py` | The prompt `designcraft-inspect_document` has exactly one row and the row names only tools the prompt holds. |
| T-032 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R031` | `tests/test_agent_rows.py` | The prompt `designcraft-lay_out_document` has exactly one row and the row names only tools the prompt holds. |
| T-033 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R032` | `tests/test_agent_rows.py` | The prompt `designcraft-run_commands` has exactly one row and the row names only tools the prompt holds. |
| T-034 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R033` | `tests/test_agent_rows.py` | The prompt `effectcraft-build_composition` has exactly one row and the row names only tools the prompt holds. |
| T-035 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R034` | `tests/test_agent_rows.py` | The prompt `effectcraft-keyframe_property` has exactly one row and the row names only tools the prompt holds. |
| T-036 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R035` | `tests/test_agent_rows.py` | The prompt `effectcraft-script_project` has exactly one row and the row names only tools the prompt holds. |
| T-037 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R036` | `tests/test_agent_rows.py` | The prompt `figcraft-batch_edits` has exactly one row and the row names only tools the prompt holds. |
| T-038 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R037` | `tests/test_agent_rows.py` | The prompt `figcraft-create_figure` has exactly one row and the row names only tools the prompt holds. |
| T-039 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R038` | `tests/test_agent_rows.py` | The prompt `figcraft-edit_layers` has exactly one row and the row names only tools the prompt holds. |
| T-040 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R039` | `tests/test_agent_rows.py` | The prompt `filmcraft-import_and_sequence` has exactly one row and the row names only tools the prompt holds. |
| T-041 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R040` | `tests/test_agent_rows.py` | The prompt `filmcraft-inspect_project` has exactly one row and the row names only tools the prompt holds. |
| T-042 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R041` | `tests/test_agent_rows.py` | The prompt `filmcraft-trim_sequence` has exactly one row and the row names only tools the prompt holds. |
| T-043 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R042` | `tests/test_agent_rows.py` | The prompt `gridcraft-analyse_data` has exactly one row and the row names only tools the prompt holds. |
| T-044 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R043` | `tests/test_agent_rows.py` | The prompt `gridcraft-edit_workbook` has exactly one row and the row names only tools the prompt holds. |
| T-045 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R044` | `tests/test_agent_rows.py` | The prompt `gridcraft-run_commands` has exactly one row and the row names only tools the prompt holds. |
| T-046 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R045` | `tests/test_agent_rows.py` | The prompt `lightcraft-develop_photo` has exactly one row and the row names only tools the prompt holds. |
| T-047 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R046` | `tests/test_agent_rows.py` | The prompt `lightcraft-query_library` has exactly one row and the row names only tools the prompt holds. |
| T-048 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R047` | `tests/test_agent_rows.py` | The prompt `lightcraft-run_commands` has exactly one row and the row names only tools the prompt holds. |
| T-049 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R048` | `tests/test_agent_rows.py` | The prompt `mailcraft-open_mailbox` has exactly one row and the row names only tools the prompt holds. |
| T-050 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R049` | `tests/test_agent_rows.py` | The prompt `mailcraft-read_messages` has exactly one row and the row names only tools the prompt holds. |
| T-051 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R050` | `tests/test_agent_rows.py` | The prompt `mailcraft-save_mailbox` has exactly one row and the row names only tools the prompt holds. |
| T-052 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R051` | `tests/test_agent_rows.py` | The prompt `mailcraft-send_message` has exactly one row and the row names only tools the prompt holds. |
| T-053 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R052` | `tests/test_agent_rows.py` | The prompt `marketing-asset-producer` has exactly one row and the row names only tools the prompt holds. |
| T-054 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R053` | `tests/test_agent_rows.py` | The prompt `materialcraft-build_material` has exactly one row and the row names only tools the prompt holds. |
| T-055 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R054` | `tests/test_agent_rows.py` | The prompt `materialcraft-export_material` has exactly one row and the row names only tools the prompt holds. |
| T-056 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R055` | `tests/test_agent_rows.py` | The prompt `materialcraft-run_commands` has exactly one row and the row names only tools the prompt holds. |
| T-057 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R056` | `tests/test_agent_rows.py` | The prompt `pdfcraft-add_bookmarks` has exactly one row and the row names only tools the prompt holds. |
| T-058 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R057` | `tests/test_agent_rows.py` | The prompt `pdfcraft-edit_pdf` has exactly one row and the row names only tools the prompt holds. |
| T-059 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R058` | `tests/test_agent_rows.py` | The prompt `pdfcraft-extract_content` has exactly one row and the row names only tools the prompt holds. |
| T-060 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R059` | `tests/test_agent_rows.py` | The prompt `pdfcraft-fill_form` has exactly one row and the row names only tools the prompt holds. |
| T-061 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R060` | `tests/test_agent_rows.py` | The prompt `pdfcraft-recognize_scans` has exactly one row and the row names only tools the prompt holds. |
| T-062 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R061` | `tests/test_agent_rows.py` | The prompt `pdfcraft-redact_document` has exactly one row and the row names only tools the prompt holds. |
| T-063 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R062` | `tests/test_agent_rows.py` | The prompt `photocraft-edit_image` has exactly one row and the row names only tools the prompt holds. |
| T-064 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R063` | `tests/test_agent_rows.py` | The prompt `photocraft-export_document` has exactly one row and the row names only tools the prompt holds. |
| T-065 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R064` | `tests/test_agent_rows.py` | The prompt `photocraft-inspect_session` has exactly one row and the row names only tools the prompt holds. |
| T-066 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R065` | `tests/test_agent_rows.py` | The prompt `product-visualizer` has exactly one row and the row names only tools the prompt holds. |
| T-067 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R066` | `tests/test_agent_rows.py` | The prompt `promo-video-editor` has exactly one row and the row names only tools the prompt holds. |
| T-068 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R067` | `tests/test_agent_rows.py` | The prompt `sales-collateral-producer` has exactly one row and the row names only tools the prompt holds. |
| T-069 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R068` | `tests/test_agent_rows.py` | The prompt `solidcraft-export_model` has exactly one row and the row names only tools the prompt holds. |
| T-070 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R069` | `tests/test_agent_rows.py` | The prompt `solidcraft-model_body` has exactly one row and the row names only tools the prompt holds. |
| T-071 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R070` | `tests/test_agent_rows.py` | The prompt `solidcraft-parameterize_design` has exactly one row and the row names only tools the prompt holds. |
| T-072 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R071` | `tests/test_agent_rows.py` | The prompt `soundcraft-edit_session` has exactly one row and the row names only tools the prompt holds. |
| T-073 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R072` | `tests/test_agent_rows.py` | The prompt `soundcraft-import_and_save` has exactly one row and the row names only tools the prompt holds. |
| T-074 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R073` | `tests/test_agent_rows.py` | The prompt `soundcraft-mix_session` has exactly one row and the row names only tools the prompt holds. |
| T-075 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R074` | `tests/test_agent_rows.py` | The prompt `texturecraft-export_textures` has exactly one row and the row names only tools the prompt holds. |
| T-076 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R075` | `tests/test_agent_rows.py` | The prompt `texturecraft-paint_mesh` has exactly one row and the row names only tools the prompt holds. |
| T-077 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R076` | `tests/test_agent_rows.py` | The prompt `texturecraft-run_commands` has exactly one row and the row names only tools the prompt holds. |
| T-078 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R077` | `tests/test_agent_rows.py` | The prompt `vectorcraft-create_illustration` has exactly one row and the row names only tools the prompt holds. |
| T-079 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R078` | `tests/test_agent_rows.py` | The prompt `vectorcraft-edit_selection` has exactly one row and the row names only tools the prompt holds. |
| T-080 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R079` | `tests/test_agent_rows.py` | The prompt `vectorcraft-export_artwork` has exactly one row and the row names only tools the prompt holds. |
| T-081 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R080` | `tests/test_agent_rows.py` | The prompt `wordcraft-format_document` has exactly one row and the row names only tools the prompt holds. |
| T-082 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R081` | `tests/test_agent_rows.py` | The prompt `wordcraft-open_and_review` has exactly one row and the row names only tools the prompt holds. |
| T-083 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R082` | `tests/test_agent_rows.py` | The prompt `wordcraft-write_document` has exactly one row and the row names only tools the prompt holds. |
| T-084 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083` | `tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names` | — builds the real server, asserts  every audited tool carries the destructive declaration, every prompt lists the destructive tools it names for approval and states what it changes, and a prompt that drops the approval is refused. |

## Row test entries

- `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1`: `tests/test_connector_surface.py::test_the_served_surface_is_complete` must observe `surface_check` still finding no gap after the split, and `::test_every_command_tool_a_prompt_names_is_declared` the generated command declarations in their own modules.
- `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static; the generator rewrites them deterministically | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` | n/a: the split adds no authorization boundary | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` |
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013` | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R013` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083` | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083` (a prompt that drops the approval fails the proving test) | n/a: the row changes static prompt text and one declaration; it holds no runtime state | n/a: the declaration and the prompts are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083` (the destructive declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration and prompt text |
