# Security & Quality Audit — Obsidian Semantic Vault MCP Plugin

- **Upstream**: `aaronsb/obsidian-mcp-plugin` (`.`)
- **Pinned Commit**: `103ee962ff879f5f062a89145969c8225f09b38c`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `234` (`2,305,800` bytes)
- Findings: `critical: 0`, `high: 25`, `medium: 13`

## AI Security & Quality Review

## Security Audit: obsidian-mcp-plugin

- **Pinned Commit**: `103ee962ff879f5f062a89145969c8225f09b38c`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `manifest.json`, `README.md`, `CLAUDE.md`, `src/main.ts`, `src/mcp-server.ts`, `scripts/scorecard.mjs`, `tests/security/safe-fetch.test.ts`

### Preflight Findings Disposition
- `CLAUDE.md:242` (`sensitive-credential-path`, high): documentation text discussing npm `package.json`/`.npmrc` install-script defaults; not secret access.
- `tests/security/safe-fetch.test.ts` (`raw-public-ip-url`, 11 high): mocked unit tests (`HopTransport`) verifying SSRF redirect blocking (`93.184.216.34` -> `127.0.0.1`, `192.168.1.1`) without opening sockets.
- `scripts/scorecard*.mjs`, `docs/scripts/adr`, `.github/workflows/scorecard-watch.yml`, `tests/*.test.ts` (`shell-exec-call`, 13 medium): repository maintenance/test scripts not bundled into the plugin runtime (`main.js`).

### Architecture & Security Controls
- Genuine Obsidian desktop plugin (`semantic-vault-mcp` v`0.13.0`) embedding an authenticated Streamable HTTP MCP server (`localhost:3001/mcp` / `https://localhost:3443/mcp`) directly inside Obsidian.
- Defaults to loopback binding (`127.0.0.1`), requires bearer API key authentication by default, and enforces strict path validation, `.mcpignore` exclusions, and toggleable read-only / per-operation permissions.

### Permissions, Env Vars & Caveats
- Requires Obsidian desktop with the **Semantic Notes Vault MCP** community plugin installed and enabled, plus the generated API key copied from plugin Settings (`Authorization: Bearer YOUR_API_KEY`).
