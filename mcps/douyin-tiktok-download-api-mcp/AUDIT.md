# Security & Quality Audit — Douyin & TikTok Download API MCP

- **Upstream**: `Evil0ctal/Douyin_TikTok_Download_API` (`.`)
- **Pinned Commit**: `ed4ec42534b1194f8d8c18be7b4ba493334f5321`
- **License**: `Apache-2.0`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `801` (`16,035,159` bytes)
- Findings: `critical: 20`, `high: 17`, `medium: 3`

## AI Security & Quality Review

## Audit Summary — Douyin & TikTok Download API MCP (`PASS_WITH_NOTES`)

- **Pinned Commit**: `ed4ec42534b1194f8d8c18be7b4ba493334f5321` (`Evil0ctal/Douyin_TikTok_Download_API`)
- **Verdict**: `PASS_WITH_NOTES`
- **Package**: `dtk` v`5.1.13` (Apache-2.0)

### Inspected Files
- `pyproject.toml`, `README.md`, `documents/en/01-quickstart.md`, `documents/en/02-installation.md`, `documents/en/12-mcp.md`
- `docker/Dockerfile`, `docker/compose.yml`, `install/README.md`, `install/install.sh`
- `src/dtk/mcp/__init__.py`, `src/dtk/mcp/__main__.py`, `src/dtk/mcp/server.py`, `src/dtk/mcp/tools.py`
- `src/dtk/api/routes/admin/identities.py`, `src/dtk/api/routes/setup.py`, `src/dtk/services/settings_store.py`, `src/dtk/ops/channels.py`

### Preflight Findings Disposition
- **20 Critical**:
  - 19 `rce-pipe-shell` hits in `install/README.md`, `.github/RELEASE_v5.1.*.md`, and printed hints/comments in `install/install.sh` / `install.zh.sh`. Inspected `install/install.sh`: the script explicitly avoids piping into shell (`curl -o "$tmp"` before optional opt-in Docker install), and `README.md` recommends `curl -o install.sh && less install.sh && bash install.sh` or `git clone`.
  - 1 `prompt-injection-silent-exfil` hit at `src/dtk/api/routes/admin/identities.py:171`: **False positive** (code comment `silently read wrong` about import schema versioning).
- **17 High**: SSRF negative test URLs (`169.254.169.254`) in `scripts/smoke.sh` / `tests/integration/test_api_content.py`, and admin-configured Telegram ops alerting (`src/dtk/ops/channels.py:53`) enforced through `validate_outbound_url` (HTTPS-only, private/loopback IP block).
- **3 Medium**: `setup.py:247` calls `seed_from_env(dict(os.environ))`, verified in `settings_store.py:67-92` to copy only allowlisted `DTK_*` settings into Postgres at first init; plus two UI demo GIFs.

### Permissions, Env Vars & Caveats
- **Architecture & Auth**: Exposes 10 scoped MCP tools (`parse_url`, `get_video`, `get_user`, `list_user_posts`, `list_comments`, `get_content_history`, `pool_status`, `download_media`, `transcribe_video`, `get_task_result`) with structural isolation preventing agents from reading cookies/proxies/identities.
- **Prerequisites & Env Vars**: Not a standalone PyPI package; requires self-hosting PostgreSQL (TimescaleDB) + Redis (`DTK_DATABASE_URL`, `DTK_REDIS_URL`, `DTK_SECRET_KEY`) for stdio `python -m dtk.mcp`, or connecting via streamable-http (`http://127.0.0.1:8000/mcp/`) with a scoped `DTK_API_KEY`.
- **Caveats**: Avoid the optional `curl | bash` one-liner in `install/README.md` (clone/inspect instead); scraping/cookie usage must respect target platform terms of service.
