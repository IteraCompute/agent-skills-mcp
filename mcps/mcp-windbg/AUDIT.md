# Security & Quality Audit — MCP Server for WinDbg

- **Upstream**: `svnscha/mcp-windbg` (`.`)
- **Pinned Commit**: `cf308c236e497ffaa613c54fc38babfa7da59409`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `154` (`10,770,075` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 6`

## AI Security & Quality Review

**Verdict:** PASS_WITH_NOTES
**Pinned Commit:** `cf308c236e497ffaa613c54fc38babfa7da59409`

### Inspected Files
- `pyproject.toml`, `server.json`, `README.md`
- `plugins/mcp-windbg/README.md`, `plugins/mcp-windbg/.mcp.json`
- `src/mcp_windbg/__init__.py`, `src/mcp_windbg/__main__.py`
- `src/mcp_windbg/server.py`, `src/mcp_windbg/server_api.py`
- `src/mcp_windbg/cdb_session.py`, `src/mcp_windbg/debug_session.py`, `src/mcp_windbg/filter_script.py`

### Findings & Disposition
- **MCP Server Verification:** Genuine runnable Python MCP server (`mcp-windbg==1.6.0`, `[project.scripts] mcp-windbg = "mcp_windbg:main"`, built on `mcp>=2.1.1,<3.0.0`) supporting `stdio` and `streamable-http` transports. Exposes 12 debugging tools (`list_dumps`, `open_cdb_dump`, `open_cdb_remote`, `open_kd_session`, `open_kd_dump`, `run_cdb_command`, `run_kd_command`, `close_cdb_session`, `close_kd_session`, `send_ctrl_break`, `wait_for_break`, `read_debugger_log`) and 3 triage prompts.
- **Preflight findings:**
  - `high` (`sensitive-credential-path` in `.gitignore:175`): Standard `.pypirc` ignore entry.
  - `medium` (`bulk-env-access` in `src/mcp_windbg/tests/test_tool_concurrency_live.py:34` and `src/mcp_windbg/tests/e2e/runner.py:170,190,219`): Test suite harnesses forwarding `os.environ` so `cdb.exe` discovery via `LOCALAPPDATA` works.
  - `medium` (`large-non-text-asset` in `src/mcp_windbg/tests/dumps/*.dmp`): Two test crash dump fixtures.

### Permissions, Env Vars & Caveats
- **Platform & Prerequisites:** Windows-only; requires Debugging Tools for Windows or Microsoft Store WinDbg (`cdb.exe` / `kd.exe`).
- **Execution Scope:** `run_cdb_command` / `run_kd_command` execute arbitrary WinDbg/CDB/KD commands on opened dumps or live targets (and `--filter-script` loads a user-specified Python hook if configured). Recommend passing `--filter-script` when analyzing dumps containing secrets/PII.
- **Env Vars:** Optional `_NT_SYMBOL_PATH` (symbol server/cache path, e.g. `SRV*C:\Symbols*https://msdl.microsoft.com/download/symbols`) and `CDB_PATH` (custom `cdb.exe` path).
