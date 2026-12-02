# Linux MCP Server Setup

Official MCP server from RHEL Lightspeed (`1.9.0`) for read-only Linux diagnostics locally or over SSH.

## Installation

Install with `uv` or `pip` (Python >= 3.11):

```bash
uv tool install linux-mcp-server==1.9.0
```

Or run directly via `uvx linux-mcp-server==1.9.0`.

## Configuration

- `LINUX_MCP_USER`: SSH username for remote hosts.
- `LINUX_MCP_SSH_KEY_PATH`: Path to your SSH private key (uses key-based auth; host key verification enabled by default).
- `LINUX_MCP_ALLOWED_LOG_PATHS`: Comma-separated allowlist of readable log files.
- `LINUX_MCP_TOOLSET`: Defaults to `fixed` (strictly read-only). Keep default unless guarded `run_script` is explicitly needed.
