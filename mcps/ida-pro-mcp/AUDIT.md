# Security & Quality Audit — IDA Pro MCP

- **Upstream**: `mrexodia/ida-pro-mcp` (`.`)
- **Pinned Commit**: `127f4da7aaad8a5eceee98b28a82f7387d22cb4f`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `213` (`6,110,618` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `127f4da7aaad8a5eceee98b28a82f7387d22cb4f`
- **Package / Version**: `ida-pro-mcp` `2.0.0` (`MIT`)

## Inspected Files
- `pyproject.toml`, `README.md`
- `src/ida_pro_mcp/server.py`, `src/ida_pro_mcp/idalib_supervisor.py`, `src/ida_pro_mcp/installer.py`, `src/ida_pro_mcp/ida_mcp/api_python.py`
- `tests/` directory listing

## Preflight Findings Disposition
- **2x High (`compiled-binary-file`)**:
  - `tests/crackme03.elf` (16,136 bytes) and `tests/typed_fixture.elf` (2,418,632 bytes, compiled from `tests/typed_fixture.c`): Benign ELF test fixtures used for automated reverse-engineering tests.

## Permissions, Env Vars & Caveats
- **Upstream Note**: README highlights the official `HexRaysSA/ida-mcp` server as an alternative and notes the older GUI plugin mode is superseded by `idalib-mcp`, while this repository remains actively maintained (v2.0.0, `pushed_at: 2026-12-02`).
- **Execution Risk**: `api_python.py` exposes `@unsafe` tools (`py_eval`, `py_exec_file`) executing arbitrary Python in the IDA Pro process via `exec`/`eval`.
- **Prerequisites & Env Vars**: Requires licensed IDA Pro `>= 8.3` (9.x recommended; IDA Free unsupported) and `idalib` activation for headless `idalib-mcp`. Optional env vars include `IDA_MCP_MAX_WORKERS`, `IDA_MCP_OPEN_TIMEOUT`, `IDA_MCP_WORKER_CALL_TIMEOUT`, `IDA_MCP_TOOL_TIMEOUT_SEC`, and `IDA_MCP_LOG_REQUESTS`.
- **Local RPC**: `ida-pro-mcp` proxies to local IDA RPC (`127.0.0.1:13337`) or spawns local `idalib` worker subprocesses.
