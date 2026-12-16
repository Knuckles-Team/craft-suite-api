# CONN-CRAFT-SUITE-API-APPS — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-CRAFT-SUITE-API-APPS-R001` | `tests/test_tier1_degrade.py::test_unconfigured_backend_lists_tools_and_refuses_typed` | With no base URL, `tools/list` holds the former nine reads among the backend tools, and a call returns `BACKEND_NOT_CONFIGURED`; with an unusable base URL the server starts and a call returns `BACKEND_CONFIG_INVALID` (`::test_unusable_backend_setting_starts_and_refuses_typed`). |
| T-002 | `CONN-CRAFT-SUITE-API-APPS-R002` | `tests/test_upstream_declarations.py::test_every_app_declared_with_roots_fail_closed` | Nineteen declarations exist with unique namespaces (`craft-anything` names the namespace `craftanything`). With both settings unset, each command line holds no root flag. With one read root set, each holds one read flag pair and no write flag, except the six flagless apps (`filmcraft`, `cadcraft`, `gridcraft`, `lightcraft`, `craft-anything` and `mailcraft`), whose command line is `<app>-cli mcp` with no root flag whatever the settings. |
| T-003 | `CONN-CRAFT-SUITE-API-APPS-R003` | `tests/test_probe_apps.py::test_probe_reports_declared_undeclared_and_missing` | A fixture CLI with `mcp` reports `exposes_mcp` true. A fixture without it reports `APP_NO_MCP`. An undeclared app that exposes `mcp` makes the exit code non-zero. |
| T-004 | `CONN-CRAFT-SUITE-API-APPS-R004` | `tests/test_local_mode.py::test_missing_cli_marks_one_upstream_unavailable` | With one app absent from `PATH`, activation of another app succeeds and `registry_status` shows the absent app as `unavailable` with `UPSTREAM_SPAWN_FAILED`. |
| T-005 | `CONN-CRAFT-SUITE-API-APPS-R005` | `tests/test_remote_overlay.py::test_example_overlay_validates_and_switches_one_app_to_http` | The example overlay validates. After the merge, one app is `http` and eighteen stay `stdio`. A literal credential in the overlay refuses with `UPSTREAM_SECRET_LITERAL`. |
| T-006 | `CONN-CRAFT-SUITE-API-APPS-R006` | `tests/test_bridge_overlay.py::test_example_bridge_overlay_validates_and_remote_address_refuses` | The example overlay validates. A non-loopback address refuses with `UPSTREAM_BRIDGE_NOT_LOOPBACK`. |
| T-007 | `CONN-CRAFT-SUITE-API-APPS-R007` | `tests/test_tool_budget.py::test_initial_list_is_tier1_plus_registry_only` | A fresh session lists the backend and registry tools only and starts no app process. After one activation it lists the thirteen plus that app's tools. |
| T-008 | `CONN-CRAFT-SUITE-API-APPS-R008` | `tests/test_phase4_gate.py::test_arbora_loads_and_unloads_one_app_group` | Against a loopback gateway, the catalog holds the facade's tools. Loading the group `photocraft` loads only photocraft tools. Unloading it leaves wordcraft loaded. |
| T-009 | `CONN-CRAFT-SUITE-API-APPS-R009` | `tests/test_phase1_gate.py::test_three_app_mvp_with_fixture_clis` | All five checks pass. The elicitation count equals one. |
| T-010 | `CONN-CRAFT-SUITE-API-APPS-R010` | `tests/test_phase2_gate.py::test_all_upstreams_isolated_failure_and_overlays` | A killed fixture app shows `unavailable` while eighteen stay callable. Both overlays validate. The drifted app shows `drifted`. |
| T-011 | `CONN-CRAFT-SUITE-API-APPS-R011` | `tests/test_phase3_gate.py::test_all_apps_have_content_and_pack_imports_clean` | Nineteen ontologies, nineteen app skills and at least one prompt per app exist. The drift check passes. The pack import reports no orphan class. |
| T-012 | `CONN-CRAFT-SUITE-API-APPS-R012` | `tests/test_phase4_gate.py::test_coverage_passes_and_pin_survives_restart` | Strict status succeeds with the facade registered. After a gateway restart the pinned tool is still loaded. |
| T-013 | `CONN-CRAFT-SUITE-API-APPS-R013` | `tests/test_artifact_exchange.py::test_every_app_declares_the_exchange_binding` | All nineteen declarations carry the binding with the four path arguments. |
| T-014 | `CONN-CRAFT-SUITE-API-APPS-R014` | `tests/test_artifact_exchange.py::test_example_exchange_file_validates_and_renders_app_folders` | The SDK parser accepts the example, and the `files` sink renders the app folder path. |
| T-015 | `CONN-CRAFT-SUITE-API-APPS-R015` | `tests/test_artifact_exchange.py::test_fixture_app_reads_exchange_input_and_publishes_output` | Both sinks hold the output, and the result holds one link. |
| T-016 | `CONN-CRAFT-SUITE-API-APPS-R016` | `tests/test_artifact_exchange.py::test_every_app_skill_states_input_forms_and_output_links` | Each skill states the input forms and the output rule. |
| T-017 | `CONN-CRAFT-SUITE-API-APPS-R017` | `tests/test_app_commands.py::test_command_tool_forwards_to_the_hidden_dispatch_tool` | One tool per registry command, the dispatch tool unlisted, a call forwarded with the command id and parameters. |
| T-018 | `CONN-CRAFT-SUITE-API-APPS-R018` | `tests/test_app_warmup.py::test_listing_answers_at_once_and_each_app_lands_with_list_changed` | The listing answers in under a second while one app warms; when it lands, its tools are listed and a listen stream receives `ToolsListChanged`. A call to a warming app waits, then refuses `APP_WARMING` (retryable); a failed app refuses `APP_REGISTRY_UNREADABLE` and loads on retry; `/ready` is 503 while warming and 200 once all settled. |
| T-019 | `CONN-CRAFT-SUITE-API-APPS-R019` | `tests/test_typed_command_schemas.py::test_photocraft_crop_is_fully_typed` | photocraft `image.crop` is typed (numbers, a range with default, booleans, an enum with default); unions and prose stay open; pdfcraft's JSON schema params are served as is. |
| T-020 | `CONN-CRAFT-SUITE-API-APPS-R020` | `tests/test_command_tool_exchange.py::test_nested_paths_are_staged_placed_and_published` | A command tool's exchange input is staged, its relative output placed in the run and published; a background export job is awaited before publishing; a failed job answers an error. |
| T-021 | `CONN-CRAFT-SUITE-API-APPS-R018.1` | `tests/test_lifecycle_readiness.py::test_backend_unconfigured_stays_unconfigured`, `tests/test_lifecycle_readiness.py::test_ready_is_true_once_no_component_is_warming` | The readiness state lives in the one machine and `/ready` renders it. |
| T-022 | `CONN-CRAFT-SUITE-API-APPS-R018.2` | `tests/test_lifecycle_readiness.py::test_probes_return_results_not_states` (planned) | A probe returns a result and no state. |
| T-023 | `CONN-CRAFT-SUITE-API-APPS-R018.3` | `tests/test_lifecycle_readiness.py::test_every_warmup_and_backend_outcome_maps_to_one_lifecycle_state` (planned) | Each outcome maps to one state. |
| T-024 | `CONN-CRAFT-SUITE-API-APPS-R018.5` | `tests/test_lifecycle_readiness.py::test_ready_is_true_once_no_component_is_warming` (planned) | The answer follows `warming` and the detail names every state. |
| T-025 | `CONN-CRAFT-SUITE-API-APPS-R018.4` | `tests/test_lifecycle_readiness.py::test_ready_shows_broken_backend_and_app_as_not_ready_and_recovers` (planned) | A broken component is visible in `/ready`. |
| T-026 | `CONN-CRAFT-SUITE-API-APPS-R001.1` | `tests/test_tier1_degrade.py::test_backend_detail_is_rendered_from_the_lifecycle_state` (planned) | One source of backend state. |
| T-027 | `CONN-CRAFT-SUITE-API-APPS-R021` | `tests/test_upstream_declarations.py::test_consent_flags_join_the_mcp_command` | mailcraft's command line carries `--allow mailbox,send` and craft-anything's carries `--deep`; the other seventeen apps' command lines hold no extra args, and `--allow-run` reaches no command line. |
| T-028 | `CONN-CRAFT-SUITE-API-APPS-R023` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-029 | `CONN-CRAFT-SUITE-API-APPS-R023` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-030 | `CONN-CRAFT-SUITE-API-APPS-R023` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-031 | `CONN-CRAFT-SUITE-API-APPS-R023` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-032 | `CONN-CRAFT-SUITE-API-APPS-R024` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-033 | `CONN-CRAFT-SUITE-API-APPS-R024` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Row test entries

- `CONN-CRAFT-SUITE-API-APPS-R023`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-CRAFT-SUITE-API-APPS-R024`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-CRAFT-SUITE-API-APPS-R022`: `tests/test_app_commands.py::test_listing_stays_within_a_gateway_response` must observe the same command tools built from the split modules, and `tests/test_app_warmup.py::test_a_call_to_a_warming_app_waits_then_refuses_retryable` must observe the warm-up refusal reading `app_warmup.WARMUP`.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CRAFT-SUITE-API-APPS-R022` | `CONN-CRAFT-SUITE-API-APPS-R018` | `CONN-CRAFT-SUITE-API-APPS-R018` | n/a: the split adds no shared mutable state; `WARMUP` has one defining module | `CONN-CRAFT-SUITE-API-APPS-R018` | `CONN-CRAFT-SUITE-API-APPS-R018` | `CONN-CRAFT-SUITE-API-APPS-R020` | `CONN-CRAFT-SUITE-API-APPS-R017` | n/a: verbatim module move; the served tool set is read from the app registries at serve time |
| `CONN-CRAFT-SUITE-API-APPS-R023` | `CONN-CRAFT-SUITE-API-APPS-R023` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-CRAFT-SUITE-API-APPS-R024` | `CONN-CRAFT-SUITE-API-APPS-R024` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
