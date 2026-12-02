# Security & Quality Audit — x-reader MCP

- **Upstream**: `runesleo/x-reader` (`.`)
- **Pinned Commit**: `0c7a128c7928bb85d34931d070856ecc289aec81`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `130` (`1,831,398` bytes)
- Findings: `critical: 2`, `high: 2`, `medium: 1`

## AI Security & Quality Review

## Security Audit: `runesleo/x-reader` (`x-reader-mcp`)

- **Pinned Commit:** `0c7a128c7928bb85d34931d070856ecc289aec81`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `pyproject.toml`, `.mcp.json`, `README.md`, `install.md`, `skills/x-reader/SKILL.md`, `x_reader/mcp_server.py`, `x_reader/reader.py`, `x_reader/usage_metrics.py`, `x_reader/fetchers/browser.py`, `x_reader/utils/url_validator.py`.
- **Preflight Findings Disposition:** All 5 preflight findings are false positives: 2 criticals (`x_reader/usage_metrics.py:202` is a SQLite `?mode=ro` safety comment; `x_reader/fetchers/browser.py:147` is a defensive regex detecting Bidi-reordered hidden text in scraped WeChat pages), 2 highs (`deploy/README.md:96`, `tests/test_hosted_hardening.py:186` test blocking of `169.254.169.254` and loopback SSRF targets), and 1 medium (`tests/test_skill_contract.py:504` reads `os.environ` in a test).
- **Required Permissions / Env Vars:** Core web reading works without secrets; optional features use `GROQ_API_KEY` (transcription), `TG_API_ID`/`TG_API_HASH` (Telegram), or local Playwright browser session files (`storage_state`).
- **Caveats:** Local generic URL fetching falls back to Jina Reader (`r.jina.ai`) when direct reading fails or matches, unless hosted isolation mode is enabled. SSE transport refuses `0.0.0.0` binding without explicit `--allow-external`.
