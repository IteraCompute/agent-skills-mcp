# Security & Quality Audit — RedNote MCP Server

- **Upstream**: `iFurySt/RedNote-MCP` (`.`)
- **Pinned Commit**: `74bf739a3db5c5b8e86fc8323ede09038cd89f48`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `22` (`269,932` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `74bf739a3db5c5b8e86fc8323ede09038cd89f48`
- **Inspected Files**: `package.json`, `README.md`, `src/index.ts`, `src/cli.ts`, `src/auth/authManager.ts`, `src/auth/cookieManager.ts`, `src/tools/rednoteTools.ts`, `src/tools/noteDetail.ts`, `src/utils/logger.ts`, `src/utils/stdioLogger.ts`
- **Preflight Findings Disposition**:
  - `medium` (`shell-exec-call`) at `src/cli.ts:9`: `exec` is only invoked in the standalone `rednote-mcp open-logs` CLI subcommand to open the local log folder (`open`/`explorer`/`xdg-open`), never exposed as an MCP tool and never executed in `--stdio` server mode.
- **MCP Verification**: Genuine MCP server (`rednote-mcp@0.2.3`) using `@modelcontextprotocol/sdk` over stdio (`rednote-mcp --stdio`), exposing `search_notes`, `get_note_content`, `get_note_comments`, and `login`.
- **Permissions / Env Vars / Caveats**: Stores Xiaohongshu session cookies locally at `~/.mcp/rednote/cookies.json` via Playwright interactive login (`rednote-mcp init`) and writes logs to the user app data directory; no credential exfiltration or unauthorized external beacons found. Requires Playwright Chromium browser (`npx playwright install`). Note: `createStdioLogger` logs stdio messages to local log files.
