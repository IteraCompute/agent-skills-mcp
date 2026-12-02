# Security & Quality Audit — Design Extract (designlang) MCP

- **Upstream**: `Manavarya09/design-extract` (`.`)
- **Pinned Commit**: `19a8b53c09c2e9dbc1f69c488b6bb14db4797a23`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1819` (`29,271,744` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 25`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES` | **Pinned Commit**: `19a8b53c09c2e9dbc1f69c488b6bb14db4797a23`

**Inspected Files**:
- `package.json`, `server.json`, `smithery.yaml`, `README.md`
- `src/mcp/index.js`, `src/mcp/server.js`, `src/mcp/extract-tools.js`
- `src/verify/ui.js`, `src/verify/brand-source.js`, `src/classifiers/smart.js`, `src/crawler.js`, `src/replay.js`, `bin/design-extract.js`, `raycast-extension/src/extract.tsx`, `vscode-extension/extension.js`

**Security & Functionality Assessment**:
`designlang` (v`13.4.1`) implements a genuine stdio MCP server (`npx designlang mcp`) using `@modelcontextprotocol/sdk`. It exposes design-token resources and 11 tools (`extract_design`, `verify_ui`, `get_tokens`, `get_colors`, `get_typography`, `get_components`, `compute_drift`, `get_findings`, `export`, etc.) backed by Playwright headless Chromium.

**Preflight Findings Disposition**:
- `sensitive-credential-path` (`.gitignore:8` `.npmrc`): Standard `.gitignore` rule; benign.
- `large-non-text-asset` (`designlang.png`): README showcase image.
- `shell-exec-call` (`bin/design-extract.js`, `src/replay.js`, `raycast-extension/`, `vscode-extension/`, `bench/`, `tests/`): `bin/design-extract.js` uses `spawn` only for CLI `--open` preview and `playwright cli.js install chromium`; `src/replay.js` invokes `ffmpeg`; IDE extensions invoke `npx designlang`. MCP server handlers do not expose shell execution.

**Required Permissions / Env Vars & Caveats**:
- Requires local Chromium (`npx designlang install-browser`) or system Chrome to crawl target URLs.
- Optional `DESIGNLANG_BRAND_TOKEN` (used only when `verify_ui` is passed a UUID brand ID) fetches brand tokens and posts slim measurements to `https://api.designlang.app`. Local `DESIGN.md`/token files run completely offline.
