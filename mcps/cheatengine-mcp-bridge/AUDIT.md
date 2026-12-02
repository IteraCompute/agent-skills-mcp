# Security & Quality Audit — Cheat Engine MCP Bridge

- **Upstream**: `miscusi-peek/cheatengine-mcp-bridge` (`.`)
- **Pinned Commit**: `6bd7ce90479250a9b4b75e7944df9c105ecb2572`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `17` (`830,354` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `6bd7ce90479250a9b4b75e7944df9c105ecb2572`  
**License:** `MIT`  

### Inspected Files
- `README.md`, `CLAUDE.md`, `.gitignore`
- `MCP_Server/mcp_cheatengine.py`, `MCP_Server/ce_tcp_relay.py`, `MCP_Server/ce_mcp_bridge.lua`, `MCP_Server/requirements.txt`

### Preflight Disposition
- **1 high (`sensitive-credential-path`)**: `.gitignore:210` contains `.pypirc`, which is a standard ignore rule preventing accidental commit of PyPI credentials. False positive.

### Security & Quality Notes
- Genuine FastMCP Python server (`mcp>=1.28,<2`, `pywin32>=306`, bridge version `12.0.0`) bridging to Cheat Engine (`ce_mcp_bridge.lua`) over a Windows Named Pipe (`\\.\pipe\CE_MCP_Bridge_v99`) or optional local TCP relay (`ce_tcp_relay.py`). No prompt injection, hidden beacons, or secret exfiltration found.
- **Required environment:** Windows host running Cheat Engine with `MCP_Server/ce_mcp_bridge.lua` loaded. Must disable Cheat Engine's *"Query memory region routines"* setting to prevent `CLOCK_WATCHDOG_TIMEOUT` BSODs.
- **High-privilege caveats:** By design for reverse engineering and debugging, the bridge exposes memory write, DLL/.NET injection (`inject_dll`, `inject_dotnet_dll`), arbitrary CE Lua execution (`evaluate_lua`), file deletion (`delete_file`), and DBK/DBVM kernel tools. Host OS command tools (`run_command`, `shell_execute`) are disabled by default via `_check_shell_gate()` and require explicit `CE_MCP_ALLOW_SHELL=1`. If using `ce_tcp_relay.py`, bind strictly to `127.0.0.1` as the relay has no authentication.
