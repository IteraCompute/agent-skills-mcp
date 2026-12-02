# Security & Quality Audit — EDA Agent MCP Server

- **Upstream**: `salitronic/eda-agent` (`.`)
- **Pinned Commit**: `2c416fdbb5fef14ce431a22748e86f1ed717d4e7`
- **License**: `Apache-2.0`
- **Category**: `eda-pcb-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1360` (`23,249,317` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 5`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `2c416fdbb5fef14ce431a22748e86f1ed717d4e7`
- **Inspected Files**: `pyproject.toml`, `server.json`, `src/eda_agent/__init__.py`, `src/eda_agent/__main__.py`, `src/eda_agent/server.py`, `src/eda_agent/devproxy.py`, `src/eda_agent/config.py`

## Preflight Findings Disposition
- **5 Medium (`bulk-env-access`)**: `src/eda_agent/devproxy.py:161` copies `os.environ` strictly to strip `EDA_AGENT_RELOAD` and set `PYTHONUNBUFFERED=1` when spawning the hot-reload child server. The remaining 4 occurrences (`tests/test_backend_leak_is_contained.py`, `tests/test_integration_tests_are_opt_in.py`, `tests/test_server_starts_per_backend.py`, `tests/test_test_session_never_reaches_a_live_altium.py`) are isolated test subprocess environments. No secret exfiltration or leakage.

## Permissions & Configuration
- **Env Vars**: Optional `EDA_AGENT_BACKEND` (`altium`, `kicad`, `easyeda`, `both`), `EDA_AGENT_TOOLSET` (`full`, `minimal`), `EDA_AGENT_WORKSPACE`, `EDA_AGENT_POINTER_FILE`.
- **Caveats**: Upstream marks the Altium DelphiScript bridge as experimental; back up open designs before granting edit permissions. Runs a local dashboard on `127.0.0.1:8766`.
