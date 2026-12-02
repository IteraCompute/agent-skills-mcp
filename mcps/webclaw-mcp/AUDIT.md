# Security & Quality Audit — Webclaw MCP

- **Upstream**: `0xMassi/webclaw` (`.`)
- **Pinned Commit**: `8b8f940bcd93cd5b2f0df2eda15e7dd6ac694555`
- **License**: `GPL-family`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `396` (`12,383,002` bytes)
- Findings: `critical: 17`, `high: 3`, `medium: 5`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `8b8f940bcd93cd5b2f0df2eda15e7dd6ac694555`

### Inspected Files
- `Cargo.toml`, `crates/webclaw-mcp/Cargo.toml`, `crates/webclaw-mcp/src/main.rs`, `crates/webclaw-mcp/src/server.rs`
- `packages/webclaw-mcp/package.json`, `packages/webclaw-mcp/webclaw-mcp.mjs`, `packages/webclaw-mcp/README.md`
- `crates/webclaw-core/src/noise.rs`, `crates/webclaw-core/src/llm/cleanup.rs`
- `crates/webclaw-fetch/src/url_security.rs`, `crates/webclaw-fetch/src/client.rs`
- `setup.sh`, `deploy/hetzner.sh`, `benchmarks/scripts/crawl_redirects.py`, `benchmarks/scripts/politeness.py`, `README.md`

### Disposition of Preflight Findings
- `crates/webclaw-core/src/noise.rs` (`prompt-injection-override`): Unit tests verifying that `webclaw-core` strips hidden prompt-injection elements (`display:none`, `visibility:hidden`, `hidden`, `<template>`) from extracted Markdown/LLM output.
- `crates/webclaw-core/src/llm/cleanup.rs` (`rce-pipe-shell`): Unit test fixture verifying CSS artifact stripping on a Deno install snippet.
- `crates/webclaw-fetch/src/url_security.rs`, `client.rs`, `crates/webclaw-mcp/src/server.rs` (`raw-public-ip-url`): Test fixtures using `93.184.215.14` / `93.184.216.34` alongside SSRF protections blocking loopback, private, link-local, and cloud metadata IPs.
- `CONTRIBUTING.md`, `setup.sh`, `deploy/hetzner.sh` (`rce-pipe-shell`): Contributor docs, interactive opt-in Ollama installer, and Hetzner VPS cloud-init script; none are executed by the MCP server.
- `benchmarks/scripts/*` (`bulk-env-access`): Benchmark scripts passing `os.environ` to child benchmark processes.
- `packages/webclaw-mcp/webclaw-mcp.mjs` (`shell-exec-call`): Zero-install launcher for `@webclaw/mcp@0.7.5` that downloads the `v0.7.5` `webclaw-mcp` release binary, checks `SHA256SUMS` (aborts on mismatch, warns if sums file is unreachable), and spawns it over stdio.

### Permissions, Environment Variables & Caveats
- Outbound HTTP/HTTPS network access (with SSRF guard; configurable via `WEBCLAW_ALLOW_CIDRS` / `WEBCLAW_PROXY`).
- Optional env vars: `WEBCLAW_API_KEY` (hosted `api.webclaw.io` fallback for anti-bot/JS/search/research), `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `OLLAMA_HOST` (for `extract`/`summarize`), `WEBCLAW_MCP_TOKEN` (required bearer auth when running `--http`).
- Note: Licensed under `AGPL-3.0-only`, and the npm launcher warns rather than failing hard if GitHub `SHA256SUMS` cannot be fetched.
