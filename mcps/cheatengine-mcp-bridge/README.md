# Cheat Engine MCP Bridge Setup

Windows MCP bridge (`v12.0.0`, MIT) connecting AI agents to Cheat Engine via FastMCP.

## Prerequisites
1. Install Python dependencies (Python 3.10+, `mcp>=1.28,<2`, `pywin32>=306`):
   ```bash
   pip install -r MCP_Server/requirements.txt
   ```
2. In Cheat Engine, disable **Settings -> Extra -> Query memory region routines** (prevents `CLOCK_WATCHDOG_TIMEOUT` BSODs with DBVM).
3. Load `MCP_Server/ce_mcp_bridge.lua` in Cheat Engine via **File -> Execute Script** (or `dofile([[...]])`) and verify `[MCP v12.0.0] MCP Server Listening on: CE_MCP_Bridge_v99`.

## Environment Variables
- `CE_MCP_TIMEOUT`: Per-tool timeout in seconds (default `30`).
- `CE_MCP_TRANSPORT`: `pipe` (default, Windows Named Pipe) or `tcp` (via `MCP_Server/ce_tcp_relay.py` bound to `127.0.0.1`).
- `CE_MCP_HOST` / `CE_MCP_PORT`: TCP relay host/port when `CE_MCP_TRANSPORT=tcp` (defaults `127.0.0.1:9876`).
- `CE_MCP_ALLOW_SHELL`: Leave unset (`run_command` / `shell_execute` are disabled by default for safety).
