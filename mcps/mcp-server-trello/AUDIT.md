# Security & Quality Audit — Trello MCP Server

- **Upstream**: `delorenj/mcp-server-trello` (`.`)
- **Pinned Commit**: `ffd680090bc3b72a285ece4744945a0ae9453fd1`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `785` (`5,447,475` bytes)
- Findings: `critical: 4`, `high: 0`, `medium: 7`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `ffd680090bc3b72a285ece4744945a0ae9453fd1`

### Inspected Files
- `package.json` (`@delorenj/mcp-server-trello`, v`2.0.0-beta.0`), `server.json`, `smithery.yaml`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/trello-client.ts`, `src/url-validator.ts`
- `skill/SKILL.md`, `skill/scripts/install.sh`, `.agents/skills/.system/plugin-creator/SKILL.md`, `_bmad/bmp/bmad-bmp-setup/SKILL.md`, `docs/mcp-documentation.md`

### Preflight Findings Disposition
- `prompt-injection-conceal` (`.agents/skills/.system/plugin-creator/SKILL.md:204`, `references/installing-and-updating.md:123`): False positive — standard Codex plugin-creator authoring guidance against recommending `marketplace add` for the default personal marketplace.
- `prompt-injection-conceal` (`_bmad/bmp/bmad-bmp-setup/SKILL.md:33`): False positive — UX prompt rule (`Never tell the user to "press enter"`).
- `rce-pipe-shell` (`docs/mcp-documentation.md:3532`): Upstream MCP protocol documentation excerpt showing `uv` installation (`curl -LsSf https://astral.sh/uv/install.sh | sh`), unused by the Trello server.
- `shell-exec-call` (`scripts/*`, `tests/*`, `skill/scripts/install.sh:33`, `docs/*`): Build/release/test scripts and optional skill installer wrapper spawning `npx -y @delorenj/mcp-server-trello`.

### Required Permissions & Env Vars
- Required: `TRELLO_API_KEY`, `TRELLO_TOKEN`.
- Optional: `TRELLO_BOARD_ID`, `TRELLO_ALLOWED_WORKSPACES` (comma-separated workspace allowlist), `https_proxy` / `HTTPS_PROXY`.

### Caveats
- Version `2.0.0-beta.0` is a prerelease package.
- Persists active board/workspace selection (non-secret IDs) to `~/.trello-mcp/config.json`.
- `src/url-validator.ts` enforces HTTPS and blocks loopback/private/link-local IPs for URL attachments.
