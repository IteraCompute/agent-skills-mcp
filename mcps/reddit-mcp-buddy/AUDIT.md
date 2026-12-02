# Security & Quality Audit — Reddit MCP Buddy

- **Upstream**: `karanb192/reddit-mcp-buddy` (`.`)
- **Pinned Commit**: `48ea55933011d93301dad09c86f2666c7f1102f7`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `67` (`5,961,623` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 6`

## AI Security & Quality Review

## Audit Summary

- **Repository**: `karanb192/reddit-mcp-buddy`
- **Pinned Commit**: `48ea55933011d93301dad09c86f2666c7f1102f7`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/cli.ts`, `src/mcp-server.ts`
- `src/core/auth.ts`, `src/core/oauth-consent.ts`, `src/tools/write.ts`

### Preflight Findings Disposition
- **3x `shell-exec-call` (medium)**: Verified in `src/cli.ts` (`spawn('tsx', ...)` only when `NODE_ENV=development`; production dynamically imports compiled `dist/index.js`), `scripts/rate-limit-tester.cjs`, and `tests/security-unit.mjs`. Safe.
- **3x `large-non-text-asset` (medium)**: Brand icons and demo GIF in `assets/`.

### Permissions, Env Vars & Caveats
- **Credential & Platform Caveat**: Requires `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET` (plus optional `REDDIT_REFRESH_TOKEN` or `REDDIT_USERNAME`/`REDDIT_PASSWORD`). As documented in `README.md`, Reddit stopped accepting new public API access requests on 2026-10-31 and ended RSS feeds on 2026-11-13 (with remaining public API access slated to end in March 2027), so only users holding pre-approved Reddit API apps can use the live Reddit tools (`reddit_explain` works offline).
- **Security Controls**: Posting/commenting tools (`create_post`, `add_comment`, `subreddit_rules`) are disabled by default, require `REDDIT_BUDDY_WRITE=true` + env user credentials + stdio transport (blocked in HTTP mode), enforce MCP elicitation or dry-run confirmation, cap hourly write rates, and redact secrets from errors. HTTP mode restricts Host headers and CORS origins.
