# Security & Quality Audit — Apple Docs MCP

- **Upstream**: `kimsungwhee/apple-docs-mcp` (`.`)
- **Pinned Commit**: `28c06cbaa896cb4f89239d30cb20152a74c78cdb`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1420` (`35,775,874` bytes)
- Findings: `critical: 0`, `high: 15`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `28c06cbaa896cb4f89239d30cb20152a74c78cdb`  
**License:** `MIT`

### Inspected Files
- `package.json`, `README.md`
- `src/index.ts`, `src/utils/http-client.ts`
- `data/wwdc/videos/2024-10155.json`

### Preflight Findings Disposition
- **`unicode-zero-width` (15 `high` findings in `data/wwdc/videos/*.json`):** Inspected `data/wwdc/videos/2024-10155.json` (lines 26, 38). Repeated `\u200b` zero-width spaces appear solely inside scraped WWDC chapter/code-example `title` strings from Apple Developer web pages, not in prompts, tool definitions, or executable code.
- **Entrypoint & Network Review (`src/index.ts`, `src/utils/http-client.ts`):** Uses `@modelcontextprotocol/sdk` over stdio, validates requested URLs via `isValidAppleDeveloperUrl` (`developer.apple.com` only), and enforces rate limiting and request concurrency queues with Safari User-Agent rotation. No credential harvesting or unauthorized exfiltration found.

### Permissions, Env Vars & Caveats
- **Permissions:** Outbound HTTPS read access to `developer.apple.com` for live doc/search queries; bundled static WWDC JSON data (`2014–2025`).
- **Env Vars (optional):** `SIMPLE_HEADERS_MODE`, `DEFAULT_ACCEPT_LANGUAGE`, `DISABLE_SEC_FETCH`, `DISABLE_DNT`, `DISABLE_LANGUAGE_ROTATION`.
- **Caveats:** Relies on Apple Developer documentation endpoints and HTML search parsing (`cheerio`), which may be affected if Apple changes markup or rate-limits requests.
