# Security & Quality Audit — LINE Bot MCP Server

- **Upstream**: `line/line-bot-mcp-server` (`.`)
- **Pinned Commit**: `3a0a0781169dab15df300977ec656682512a1821`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `80` (`1,538,325` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

# Security Audit: LINE Bot MCP Server (`line/line-bot-mcp-server`)

- **Pinned Commit**: `3a0a0781169dab15df300977ec656682512a1821`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `README.md`, `package.json`, `package-lock.json`, `manifest.json`, `.npmrc`, `Dockerfile`, `src/index.ts`, `src/version.ts`, `src/tools/createRichMenu.ts`, `.github/scripts/update-version.mjs`, `.github/workflows/release.yml`

## Preflight Findings Disposition
1. **Medium (`shell-exec-call` in `.github/scripts/update-version.mjs:2`)**: Only runs `git diff --numstat` and `git diff -U5` during CI release version bumping; not included in runtime `dist/`.
2. **High (`sensitive-credential-path` in `.github/workflows/release.yml:20`)**: Comment (`# Setup .npmrc file to publish to GitHub Packages`) in CI workflow; `.npmrc` at repo root enforces `ignore-scripts=true` and `min-release-age=7`.

## Runtime & Security Notes
- Genuine stdio MCP server built on `@modelcontextprotocol/server` and `@line/bot-sdk`.
- **Required Env Vars**: `CHANNEL_ACCESS_TOKEN` (required); optional `DESTINATION_USER_ID`, `LINE_MESSAGING_API_BASE_URL`, `PUPPETEER_EXECUTABLE_PATH`.
- **Caveats**: `create_rich_menu` renders local Marp HTML templates via Puppeteer launched with `--no-sandbox` and `--disable-web-security` (also saves a PNG copy to `/tmp`). `package.json` carries a `0.0.1-local` placeholder while `manifest.json` declares `0.3.0`. Upstream README notes preview/experimental status.
