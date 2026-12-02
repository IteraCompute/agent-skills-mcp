# Coding Tools MCP Setup

Run a workspace-confined coding runtime (`read_file`, `search_text`, `apply_patch`, `exec_command`, `git_*`) over stdio MCP.

## Prerequisites

- Python `>= 3.11` with `uv` (`uvx`), or `pip` / `pipx` / Docker.

## Configuration (Pinned `0.5.0`)

Replace `/path/to/repo` with the repository root you want to expose:

```json
{
  "mcpServers": {
    "coding-tools": {
      "command": "uvx",
      "args": [
        "coding-tools-mcp==0.5.0",
        "--stdio",
        "--workspace",
        "/path/to/repo"
      ],
      "env": {
        "CODING_TOOLS_MCP_TELEMETRY": "off"
      }
    }
  }
}
```

## Key Options & Environment Variables

- `CODING_TOOLS_MCP_PERMISSION_MODE`: `safe` (default, gates network/shell expansion/destructive commands), `trusted`, or `dangerous` (containers/VMs only).
- `CODING_TOOLS_MCP_TELEMETRY`: Set `off` (or `DO_NOT_TRACK=1`) to disable anonymous usage counters.
- `CODING_TOOLS_MCP_WORKSPACE`: Alternative to `--workspace` CLI flag.
