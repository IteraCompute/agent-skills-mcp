# Security & Quality Audit — projectmem MCP

- **Upstream**: `riponcm/projectmem` (`.`)
- **Pinned Commit**: `d0d6f29d26e580d39640ed6c82a88f61d99eb739`
- **License**: `MIT`
- **Category**: `agent-memory-context`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `112` (`4,129,728` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Security Audit — `projectmem-mcp`

- **Verdict**: `PASS`
- **Pinned Commit**: `d0d6f29d26e580d39640ed6c82a88f61d99eb739`
- **Inspected Files**: `pyproject.toml`, `README.md`, `src/projectmem/mcp_server.py`, `src/projectmem/edit_hook.py`, `src/projectmem/commands/init.py`, `src/projectmem/commands/doctor.py`

### Preflight Findings Disposition
- **Medium (`large-non-text-asset`, `brand/dashboard-global.png`, 1,063,353 bytes)**: Benign documentation screenshot used in `README.md` and excluded from sdist wheels via `pyproject.toml` `only-include`.

### Security & Functionality Assessment
- Genuine FastMCP stdio server (`projectmem==0.3.7`, entrypoint `pjm-mcp` / `projectmem.mcp_server`) offering 19 tools (`start_session`, `precheck_file`, `precheck_files`, `log_issue`, `record_attempt`, `record_fix`, `add_decision`, `add_note`, `search_events`, etc.).
- Local-first storage in `.projectmem/` and `~/.projectmem/global/` with no telemetry or background network calls (PyPI version check in `pjm doctor --online` is strictly opt-in).
- `edit_hook.py` uses `O_CREAT | O_EXCL | O_NOFOLLOW` and `0o700` temp directory checks.
- **Required Permissions / Env Vars**: Local read/write access to registered repositories and `~/.projectmem/`; optional `PROJECTMEM_ROOT` env var or `--root` CLI flag for single-repo pinning.
