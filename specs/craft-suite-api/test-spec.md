# CONN-CRAFT-SUITE-API — Verification plan

Governing specification: [spec.md](spec.md).

These acceptance targets require connector-specific execution and review.
Test names describe source mappings, not successful runs or delivery receipts.
Native content listing needs a connector-owned integration test before the content requirement is delivered.

| Requirement | Verification target |
|---|---|
| `CONN-CRAFT-SUITE-API-R001` | `tests/test_auth.py::test_client_resolves_reference_and_cleans_up` must observe the resolved `session` header, a redacted auth repr and the cleanup on close. |
| `CONN-CRAFT-SUITE-API-R002` | `tests/test_api_wrapper.py::test_oversized_response_rejected`, `::test_redirect_not_followed`, `::test_response_deadline_enforced` and `::test_invalid_provider_origin_rejected` must exercise oversized responses, redirects, deadlines and rejected origins through the real client. |
| `CONN-CRAFT-SUITE-API-R003` | `tests/test_artcraft_mcp_validation.py::test_mcp_instance_registration` must construct the production server without vendor requests and list one `craft_suite_` tool per backend operation plus the registry tools. |
| `CONN-CRAFT-SUITE-API-R004` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` and `tests/test_source_contract.py::test_served_prompts_match_admitted_capabilities` must list the packaged skills, ontology and prompts through the production server. |
| `CONN-CRAFT-SUITE-API-R005` | `tests/test_source_contract.py::test_unscoped_ingestion_is_unavailable` must reject import of the removed ingestion starter. |
| `CONN-CRAFT-SUITE-API-R006` | `tests/test_destructive_confirmation_transports.py::test_stdio_no_auth_destructive_call`, `::test_http_no_auth_localhost_destructive_call` and `::test_http_jwt_destructive_call` must show over each transport that the tool offers no `confirm`, that a call without an approval sends nothing, and that an approved call is sent once, with and without elicitation. |
| `CONN-CRAFT-SUITE-API-R007` | `tests/test_backend_tools.py::test_every_operation_is_one_typed_tool` must list at least `operation_count()` tools (268 or more) with unique names of 64 characters or fewer, a typed schema for every property, an output schema, and no `confirm` input; `::test_served_document_is_built_from_the_pinned_source` must find no committed generated description and a shipped document matching its pin. |
| `CONN-CRAFT-SUITE-API-R008` | `tests/test_backend_tools.py::test_unconfigured_backend_refuses_typed`, `::test_writes_disabled_refuse_typed_and_audit`, `::test_a_write_is_sent_only_after_an_approval` and `::test_upload_sends_the_decoded_file_as_a_binary_part` must show typed refusals for generation, upload and account writes, audit records, no request before the approval, and the decoded file bytes in the multipart request. |
| `CONN-CRAFT-SUITE-API-R009` | `tests/test_backend_tools.py::test_hot_path_read_reaches_the_exact_route_with_the_session` must observe one request to `/v1/tags/list` with the `session` header and a structured result equal to the response, in under one second. |

The owner must retain failure evidence and use canonical lifecycle tooling to regenerate `status.json`.

## Adoption of scion-sdk 0.10.0 (`CONN-CRAFT-SUITE-API-R010`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-CRAFT-SUITE-API-R010` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-CRAFT-SUITE-API-R011`: `tests/test_backend_tools.py::test_every_operation_is_one_typed_tool` must observe the same typed tools with the governance in `backend_governance.py`, and `tests/test_lifecycle_readiness.py` must observe the transition refusals unchanged with the keyword-only failure count.
- `CONN-CRAFT-SUITE-API-R012`: `tests/test_scion_sdk_line.py::test_the_scion_sdk_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.18.0,<0.19, reads uv.lock for a resolved 0.18.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-CRAFT-SUITE-API-R013`: `tests/test_cad_frames.py::test_frame_anchors_export_the_datum_frames` and `tests/test_cad_frames.py::test_a_drawing_without_frames_exports_empty` (planned) — the first exports a fixture drawing's datum frames and asserts the four fields per record with metres-normalised transforms, the second asserts the empty export and that a malformed datum refuses CAD_FRAME_ANCHOR_INVALID.
- `CONN-CRAFT-SUITE-API-R014`: `tests/test_backend_requests.py::test_an_operation_sends_every_argument` builds arguments from the served schema of each operation, sends them and reads each one back from the address, the query or the body.
- `CONN-CRAFT-SUITE-API-R015`: `tests/test_backend_identifiers.py::test_a_withheld_field_is_in_no_answer` sends the published answer and looks for the field in both forms of the served one and in its schema.
- `CONN-CRAFT-SUITE-API-R016`: `tests/test_backend_identifiers.py::test_an_answer_gives_the_argument_of_the_next_tool` takes a key from one answer and reads it in the address of the next request; `::test_every_statement_holds_and_no_credential_is_stated` finds no fault in the two tables.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CRAFT-SUITE-API-R006` | `CONN-CRAFT-SUITE-API-R008` (an argument of the call is never an approval) | `CONN-CRAFT-SUITE-API-R006` (without a gate that can redeem an approval the write is refused) | n/a: the SDK redeems an approval once | n/a: nothing is sent before the decision | `CONN-CRAFT-SUITE-API-R006` (an approved write is sent once) | `CONN-CRAFT-SUITE-API-R002` | `CONN-CRAFT-SUITE-API-R006` | `CONN-CRAFT-SUITE-API-R006` (a caller that sends `confirm` is refused) |
| `CONN-CRAFT-SUITE-API-R007` | `CONN-CRAFT-SUITE-API-R007` (a document that does not match its pin is refused) | n/a: the document ships in the package | n/a: the document is corrected once, before the first call | n/a: the server starts with every tool or not at all | n/a: the correction is a pure function | n/a: no input or output | `CONN-CRAFT-SUITE-API-R006` | `CONN-CRAFT-SUITE-API-R007` (a new download is a new pin) |
| `CONN-CRAFT-SUITE-API-R008` | `CONN-CRAFT-SUITE-API-R008` (a file part that is no base64 is refused) | `CONN-CRAFT-SUITE-API-R008` (an unconfigured backend is refused) | n/a: each call is decided alone | n/a: a refused call sends nothing | n/a: a write is never sent again by the connector | `CONN-CRAFT-SUITE-API-R002` | `CONN-CRAFT-SUITE-API-R006` | n/a: no stored form changes |
| `CONN-CRAFT-SUITE-API-R011` | `CONN-CRAFT-SUITE-API-R008` | `CONN-CRAFT-SUITE-API-R008` | n/a: the split adds no shared mutable state; the governance keeps one middleware instance per server | n/a: no partial-failure path changes; the gate refuses every call wholesale | n/a: the backend tier has no retry path | `CONN-CRAFT-SUITE-API-R002` | `CONN-CRAFT-SUITE-API-R006` | n/a: verbatim module move; the served document pin is unchanged |
| `CONN-CRAFT-SUITE-API-R012` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-CRAFT-SUITE-API-R012` (the bound test fails when a pin leaves the 0.18 line or the lock resolves another line) |
| `CONN-CRAFT-SUITE-API-R013` | `CONN-CRAFT-SUITE-API-R013` refuses a datum entity that cannot be shaped into an anchor with CAD_FRAME_ANCHOR_INVALID. | n/a: the export reads through the existing drawing query tools served by `CONN-CRAFT-SUITE-API-R004`; a backend failure surfaces through the governed surface's own typed failures. | n/a: one export is one read-only call per drawing. | n/a: the export writes nothing; a failed export returns no records. | n/a: the export is pure and repeats with the same anchors. | n/a: the export carries no bound of its own; the governed surface bounds the backend call. | n/a: the export rides the governed tool surface's credential and audit path; it adds no credential. | n/a: the shaping layer reads the drawing as served; a backend schema change surfaces as the governed surface's typed failure. |
| `CONN-CRAFT-SUITE-API-R014` | `CONN-CRAFT-SUITE-API-R014` (a parameter that the document describes nowhere is a text) | n/a: the document ships in the package | n/a: the correction is a pure function of the pinned document | n/a: the whole document is corrected before the first tool exists | n/a: the correction is a pure function of the pinned document | n/a: no input or output | `CONN-CRAFT-SUITE-API-R006` | `CONN-CRAFT-SUITE-API-R014` (a new download is corrected by the same rule) |
| `CONN-CRAFT-SUITE-API-R015` | `CONN-CRAFT-SUITE-API-R015` (an answer without the field stays as it is) | n/a: no further dependency | n/a: each answer is handled alone | n/a: an answer that is refused holds no field | n/a: the rule is a pure function | `CONN-CRAFT-SUITE-API-R002` | `CONN-CRAFT-SUITE-API-R015` | n/a: no stored form changes |
| `CONN-CRAFT-SUITE-API-R016` | `CONN-CRAFT-SUITE-API-R016` (an unknown field stays masked) | n/a: the tables ship in the package | n/a: the tables are read once | n/a: a wrong statement leaves its field masked | n/a: the mask is a pure function | n/a: no wait | `CONN-CRAFT-SUITE-API-R016` (a key or a session stays masked) | `CONN-CRAFT-SUITE-API-R016` (a renamed type is masked and fails the test) |
