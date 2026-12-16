# CONN-CRAFT-SUITE-API-APPS research: the ArtCraft suite as one MCP facade

This file records what the rows rely on. It describes capabilities of the ArtCraft system and the facade.

## Capabilities of the ArtCraft system

- The vendor ships sixteen app command-line programs with an `mcp` subcommand (designcraft, gridcraft, lightcraft, materialcraft and texturecraft joined the original eleven): photocraft, wordcraft, pdfcraft, solidcraft, vectorcraft, figcraft, effectcraft, filmcraft, soundcraft, deckcraft and cadcraft. Lightcraft, designcraft and gridcraft do not today.
- The launcher's suite is nineteen apps. The three beyond the sixteen — anicraft, craft-anything and mailcraft — are third-party or community builds, and each ships an `mcp` subcommand that answers the stdio handshake (verified live: anicraft 0.2.1 serves five tools, craft-anything 0.6.1 serves thirty typed tools, mailcraft 0.15.0 serves twenty). Craft-anything is the only app whose name breaks the SDK's namespace grammar (hyphen); it is served under the namespace `craftanything`.
- A live smoke on a host started photocraft (26 tools), wordcraft (17 tools) and solidcraft (21 tools). Each answered the MCP handshake with protocol version 2025-06-18. Pdfcraft exposes about 170 tools. The suite exposes more than 400.
- Each app `mcp` subcommand takes separate read and write automation roots. An omitted root denies access. A bridge option attaches the subcommand to a running desktop app on a loopback address with a control token or a token file.
- Tool names such as `execute`, `save`, `export` and `screenshot` occur in several apps.

## Findings

- A model cannot take 400 tools at once. Activation per app is required, and a gateway that needs the whole catalog loads and unloads by group.
- A destructive call asks the user a question. The facade must forward that question once and must not add a second prompt.
- A remote app needs an operator-supplied URL, a credential reference and a TLS profile. A desktop bridge needs a token that never appears in a command line.
- A stdio child per client session would multiply processes. The SDK pools them.

## Decisions

See "Decisions" in `plan.md`.

## Open items

None.
- The hosting rule and the digest reference implementation are owned in pipelines (PIPE-PAGES-R071): CONN-CRAFT-SUITE-API-APPS-R023 and CONN-CRAFT-SUITE-API-APPS-R024 consume them by reference; this connector commits the scene sources, the digest record and the README embed.
