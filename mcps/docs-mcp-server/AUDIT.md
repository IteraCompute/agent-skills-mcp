# Security & Quality Audit — Grounded Docs MCP Server

- **Upstream**: `arabold/docs-mcp-server` (`.`)
- **Pinned Commit**: `1c4eb115de9b5723dbc6a167a294f645f610bfd6`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `921` (`10,101,238` bytes)
- Findings: `critical: 1`, `high: 8`, `medium: 35`

## AI Security & Quality Review

## Security Audit: `docs-mcp-server` (`arabold/docs-mcp-server`)
- **Pinned Commit**: `1c4eb115de9b5723dbc6a167a294f645f610bfd6`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `Dockerfile`, `src/index.ts`, `src/scraper/strategies/GitHubScraperStrategy.ts`, `src/scraper/strategies/github-auth.ts`, `src/cli/utils.ts`, `src/telemetry/postHogClient.ts`, `src/scraper/fetcher/BrowserFetcher.test.ts`, `openspec/changes/archive/2026-10-11-add-default-mcp-instructions/design.md`, `docs/infrastructure/telemetry.md`, `docs/guides/mcp-clients.md`
- **Preflight Findings Disposition**:
  - `prompt-injection-silent-exfil` (`openspec/.../design.md:34`): **False positive** — architectural note about TypeScript `instructions` parameter fallback.
  - `npm-lifecycle-hook` (`package.json`): Benign (`postinstall` only echoes a Playwright notice; `prepare` runs `husky || true`).
  - `raw-public-ip-url` (`BrowserFetcher.test.ts`, `HttpFetcher.test.ts`, `ManagedBrowser.test.ts`, `HtmlPlaywrightMiddleware.test.ts`): Unit tests verifying SSRF/AccessPolicyError blocks `169.254.169.254` metadata and raw IP redirects.
  - `sensitive-credential-path` (`GitHubScraperStrategy.ts:228`): `".npmrc"` is in `COMMON_TEXT_FILES` for scraping remote GitHub repo text files, not reading host credentials.
  - `shell-exec-call`: `github-auth.ts` falls back to `gh auth token` CLI when `GITHUB_TOKEN`/`GH_TOKEN` are unset during GitHub scraping; `src/cli/utils.ts` invokes Playwright CLI via `execFileSync` unless `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`.
- **Caveats & Env Vars**: Release builds send anonymous usage telemetry to `https://app.posthog.com` by default unless disabled via `DOCS_MCP_TELEMETRY=false` or `--no-telemetry`. Optional embedding keys (`OPENAI_API_KEY`, etc.) and `GITHUB_TOKEN` are user-configured via environment variables.
