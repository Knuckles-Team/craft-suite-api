# Usage and validation boundary

Every backend operation is one typed tool, `craft_suite_<operationId>`, generated
from the backend's published API description. See the
[README](https://github.com/Knuckles-Team/craft-suite-api/blob/main/README.md#backend-tools)
for the classes, settings and refusal shapes.

- Reads run directly. Pass returned cursors unchanged to page.
- Writes (generation, upload, account, moderation and other changes) need
  `CRAFT_SUITE_API_ALLOW_WRITES=true` and the approval of a person. A call without
  one is refused with `approval_required`; no argument of the call gives it.
- A generation runs without an approval while the switch is on. When your account pays
  credits for a generation, keep the switch off. A generation that can also publish its
  result asks, and so does everything that buys credits.
- An answer shows the key of a record (`user_token`, `folder_token`, `token` of a
  media file), so give it to the next tool. API keys, sessions and every field that
  the backend does not describe read `[REDACTED_SECRET]`.
- Upload tools take the file as base64 text in the `file` argument.
- With no `CRAFT_SUITE_API_BASE_URL`, every backend call returns
  `BACKEND_NOT_CONFIGURED`.
- Every write decision (`refused`, `unconfirmed`, `sent`) is logged to
  `craft_suite_api.audit` with the tool and write class.

Graph ingestion is unavailable. A tenant/source-scoped mapping and a complete
receipt contract need a separate review.
