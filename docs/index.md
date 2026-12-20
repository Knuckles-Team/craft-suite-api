# Craft

Connects to Craft so you can open and save CAD drawings, render documents, record findings, and export evidence files.

**Ask your agent**

- Which layers are in the open drawing?
- Can you export this drawing as a PNG?
- What findings are open for this target?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Craft tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install craft-suite-api
```

**What needs your approval.** Anything that changes data asks first, for example `cadcraft_new_drawing`, `cadcraft_save`, `cadcraft_cmd_layer_new`, `cadcraft_cmd_text`.

## Overview

`craft-suite-api` wraps the target service with typed, deterministic MCP tools.

Tools resolve `CRAFT_SUITE_API_BASE_URL`, `CRAFT_SUITE_API_TOKEN_REF`, and the SDK TLS
profile when invoked. Discovery requires no vendor credentials or live service.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-launch: **[Installation](installation.md)** — source environment and the unqualified local-source image recipe.
- :material-server-network: **[Deployment](deployment.md)** — run local transports or connect through an authenticated TLS ingress.
- :material-console: **[Usage](usage.md)** — the MCP tools, the Python client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy the target service with Docker.
- :material-sitemap: **[Overview](overview.md)** — the action-routed tool surface and architecture.
- :material-graph: **[Concepts](concepts.md)** — the CONCEPT ID registry.

</div>
