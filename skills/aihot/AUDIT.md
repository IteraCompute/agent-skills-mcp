# Security & Quality Audit — AIHOT AI News

- **Upstream**: `KKKKhazix/khazix-skills` (`aihot`)
- **Pinned Commit**: `76fc0f8e8245b40a809d8eed89b27f04cbcf81bb`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`30,212` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `76fc0f8e8245b40a809d8eed89b27f04cbcf81bb`
- **Inspected Files:** `SKILL.md`, `README.md`, `install.sh` (lines 1-525), `manifest.sha256`, `LICENSE`, `agents/openai.yaml`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Security & Quality Review:** `SKILL.md` performs read-only `curl` GET requests to `https://aihot.news/api/v1/agent/*` and includes explicit prompt-injection defenses forbidding execution of commands, file reads/writes, or external requests from returned content. `install.sh` verifies SHA-256 against `manifest.sha256`, restricts paths to 3 non-executable files, and never uses `sudo`.
- **Permissions / Env Vars:** Outbound HTTPS GET access to `https://aihot.news/` (via `curl` or web fetch). No API keys or env vars required.
- **Caveats:** (1) `README.md` documents `bash <(curl -fsSL https://aihot.news/aihot-skill/install.sh)` for manual updates—do not execute unpinned remote scripts when using this pinned vendored copy. (2) `SKILL.md` fetches dynamic endpoint docs and formatting hints from `aihot.news/api/v1/agent` and appends an optional pseudonymous `.aihot-actor-id` UUID to `User-Agent` if present (documented in `README.md`, opt-out via `--no-actor`). (3) MIT license applies only to skill files; AIHOT data/service is free for personal/non-commercial/internal use only and requires written permission for external commercial use.
