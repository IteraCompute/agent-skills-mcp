# MCP Server for WinDbg (`mcp-windbg==1.6.0`)

A Model Context Protocol server bridging AI assistants with Windows Debugging Tools (`cdb.exe` and `kd.exe`) for crash dump triage, user-mode remote debugging, and kernel debugging.

## Prerequisites
- **Windows** with [Debugging Tools for Windows](https://developer.microsoft.com/en-us/windows/downloads/windows-sdk/) or [WinDbg from the Microsoft Store](https://apps.microsoft.com/detail/9pgjgd53tn86) (`cdb.exe` / `kd.exe`).
- **[uv](https://docs.astral.sh/uv/)** (provides `uvx`) or Python 3.10+.

## Setup (stdio via uvx)
```json
{
  "mcpServers": {
    "mcp-windbg": {
      "command": "uvx",
      "args": ["mcp-windbg==1.6.0"],
      "env": {
        "_NT_SYMBOL_PATH": "SRV*C:\\Symbols*https://msdl.microsoft.com/download/symbols"
      }
    }
  }
}
```

## Optional Arguments & Environment Variables
- `_NT_SYMBOL_PATH`: Symbol search/cache path (defaults to Microsoft symbol server in the config above).
- `CDB_PATH` / `--cdb-path` / `--kd-path`: Override auto-detected `cdb.exe` or `kd.exe` paths.
- `--filter-script <path>`: Optional Python hook (`process_input` / `process_output`) to redact PII or secrets from crash dump outputs.
- `--transport streamable-http --host 127.0.0.1 --port 8000`: Run as a local HTTP MCP endpoint instead of stdio.
