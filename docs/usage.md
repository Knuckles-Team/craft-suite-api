# Usage and validation boundary

Every backend operation is one typed tool, `craft_suite_<operationId>`, generated
from the backend's published API description. Examples are
`craft_suite_list_tags_handler`, `craft_suite_omni_gen_image_models_handler`,
`craft_suite_omni_api_image_generate_handler` and
`craft_suite_omni_upload_image_media_file_handler`. Inputs and outputs are typed
from the description, and reads (GET) are annotated read-only.

## Write classes

Each operation is classified from its method and path. A GET is a `read`; every other
operation is one write class.

| Class | Policy |
| --- | --- |
| read | Runs directly. |
| generation | Write: operator switch plus confirmation. |
| upload | Write. The file part is base64 text, sent as a binary multipart part. |
| account | Write (sessions, keys, credentials, profile). |
| moderation | Write. |
| write | Write (folders, tags, bookmarks, ratings and other changes). |

## Settings and refusals

| Setting | Meaning |
| --- | --- |
| `CRAFT_SUITE_API_BASE_URL` | The backend HTTPS origin, without a path. Unset: every backend call refuses. |
| `CRAFT_SUITE_API_TOKEN_REF` | An SDK credential reference (for example `env://CRAFT_SUITE_SESSION`) sent as the `session` header. |
| `CRAFT_SUITE_API_ALLOW_WRITES` | Default false. Enables writes; each one still needs confirmation (elicited, or `confirm=true`). |
| `CRAFT_SUITE_API_ALLOW_PLAINTEXT` | Default false. Allows a credential over plain HTTP. |

Every refusal is a typed result `{cancelled, operation, reason, write_class}`:
`BACKEND_NOT_CONFIGURED` with no base URL, `WRITES_DISABLED` without the operator
switch, or the SDK confirmation refusal.

## Request limits

TLS verification stays on. Redirects are not followed, each request is tried once with a 30 s timeout, and
responses are capped at 16 MiB (a larger response is refused).

## Behaviour

- Reads run directly. Pass returned cursors unchanged to page.
- Writes (generation, upload, account, moderation and other changes) need
  `CRAFT_SUITE_API_ALLOW_WRITES=true` and a confirmation. A client that can elicit
  is asked once; a client that cannot is refused with a typed result and may repeat
  the call with `confirm=true`. `confirm` is never sent to the backend.
- Upload tools take the file as base64 text in the `file` argument.
- With no `CRAFT_SUITE_API_BASE_URL`, every backend call returns
  `BACKEND_NOT_CONFIGURED`.
- Every write decision (`refused`, `unconfirmed`, `sent`) is logged to
  `craft_suite_api.audit` with the tool and write class.

Graph ingestion is unavailable. A tenant/source-scoped mapping and a complete
receipt contract need a separate review.

## Provenance of the backend description

`craft_suite_api/api_spec/backend.openapi.json` is the backend's published API
description, kept byte for byte and pinned by sha256 in
`craft_suite_api/api_spec/backend.source.json`. Both ship in the package. When the
server first builds the backend tools, `craft_suite_api/backend_spec.py` checks the pin
and repairs the document's known defects in memory: a `$ref` to a schema the document
omits becomes a typed open object, a parameter without a schema becomes a string, a
multipart upload documented as a bogus `request` path parameter gets its real form
body, and the session credential scheme is declared. Each operation is also classified
for governance. Nothing generated is committed and there is no regenerate step.

The backend source is under its own source-available licence; only the interface
description is used. To take a new description, replace the pinned file, update the
sha256 in `backend.source.json` and run the tests.

Tests use the real SDK HTTP, auth and MCP components with a fake transport at the
backend boundary. Writes are proven there; live writes need the operator switch and a
backend credential.
