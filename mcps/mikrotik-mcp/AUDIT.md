# Security & Quality Audit — MikroTik MCP Server

- **Upstream**: `wiresage/mikrotik-mcp` (`.`)
- **Pinned Commit**: `9161d0eacecd722c8d90b422069cedc8bb119974`
- **License**: `MIT`
- **Category**: `smart-home-iot`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `225` (`1,991,080` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 1`

## AI Security & Quality Review

## Audit Summary: `mikrotik-mcp`

- **Pinned Commit**: `9161d0eacecd722c8d90b422069cedc8bb119974`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `pyproject.toml`, `server.json`, `Dockerfile`, `src/mcp_mikrotik/__init__.py`, `src/mcp_mikrotik/__main__.py`, `src/mcp_mikrotik/server.py`, `docs/getting-started/installation.md`, `docs/integrations/claude-code.md`, `tests/smoke_multi_device.py`, `tests/unit/scope/system/test_scheduler.py`

### Preflight Findings Disposition
- `high` x3 (`docs/integrations/claude-code.md:28,35,46`): Documentation instructions showing how to generate and deploy a dedicated SSH key (`~/.ssh/mcp-server-mikrotik`) for MikroTik authentication. Benign.
- `high` (`tests/unit/scope/system/test_scheduler.py:14`): Synthetic `LEAKY` test string containing a fake Telegram bot token URL used to verify `on-event` secret redaction in unit tests. Benign.
- `medium` (`tests/smoke_multi_device.py:64`): Local Docker smoke test cloning `os.environ` to launch the subprocess server. Benign.

### Required Environment Variables & Permissions
- Single-device: `MIKROTIK_HOST`, `MIKROTIK_USERNAME`, `MIKROTIK_PASSWORD` (or `MIKROTIK_KEY_FILENAME` / SSH agent), `MIKROTIK_PORT` (default `22`).
- Multi-device: `MIKROTIK_INVENTORY_FILE` or `MIKROTIK_INVENTORY`.
- Safety controls: `MIKROTIK_READ_ONLY`, `MIKROTIK_SENSITIVE_HIDING`, and HTTP `MIKROTIK_MCP__ALLOWED_HOSTS` / `MIKROTIK_MCP__ALLOWED_IPS`.

### Caveats
- Grants an AI assistant SSH command execution on RouterOS devices; use `MIKROTIK_READ_ONLY=true` and a dedicated least-privilege RouterOS account where write access is unnecessary.
- `pyproject.toml` holds `0.0.0` placeholder replaced at release time; `server.json` pins `0.14.1.0` (`mcp-server-mikrotik`).
