# Security & Quality Audit — anymd MCP

- **Upstream**: `SylphxAI/anymd` (`.`)
- **Pinned Commit**: `96babba962e3a33d2048904b0d14195549baa8ec`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1554` (`13,676,169` bytes)
- Findings: `critical: 0`, `high: 52`, `medium: 2`

## AI Security & Quality Review

## Security Audit: `SylphxAI/anymd` (`anymd-mcp`)

- **Pinned Commit:** `96babba962e3a33d2048904b0d14195549baa8ec`
- **Verdict:** `PASS`
- **Inspected Files:** `Cargo.toml`, `server.json`, `Dockerfile`, `package.json`, `README.md`, `packages/anymd/package.json`, `packages/anymd/bin/anymd.js`, `crates/anymd/src/main.rs`, `crates/anymd/src/lib.rs`, `apps/web/playwright.config.ts`, `apps/web/public/examples/mcp-call.mjs`, `bench/reference/slides-epa-1bp.txt`.
- **Preflight Findings Disposition:** 52 high `unicode-zero-width` findings are `\u200b` zero-width spaces in `bench/reference/slides-epa-1bp.txt` (EPA PDF benchmark ground-truth fixture). 2 medium `shell-exec-call` findings are `execFileSync('openssl', ...)` in Playwright E2E test config (`apps/web/playwright.config.ts`) and `spawn` in a standalone MCP example script (`apps/web/public/examples/mcp-call.mjs`). All benign.
- **Required Permissions / Env Vars:** No API key required for core local conversion (`read`, `outline`, `search`, `inspect`). Supports `--allow-dir` / `MCP_PDF_ALLOWED_DIRS` to confine filesystem reads and `ANYMD_CACHE_DIR` for extracted image cache.
- **Caveats:** Optional Pro tools (`cite_check`, `video_timeline`, `render_frame`) require a one-time license activation (`anymd login`). URL fetches enforce SSRF checks against loopback/private IPs and redirects.
