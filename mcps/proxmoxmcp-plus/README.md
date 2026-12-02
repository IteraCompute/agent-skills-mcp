# ProxmoxMCP-Plus Setup

MCP and OpenAPI server for managing Proxmox VE VMs, LXCs, snapshots, backups, storage, and cluster tasks.

## Prerequisites
- Python 3.11+ with `uv` (`uvx`) or `pip`
- A Proxmox VE API token (`PROXMOX_USER`, `PROXMOX_TOKEN_NAME`, `PROXMOX_TOKEN_VALUE`) with least-privilege permissions

## Installation & Configuration

Run directly via `uvx` with the pinned package version:

```json
{
  "mcpServers": {
    "proxmox-mcp-plus": {
      "command": "uvx",
      "args": ["proxmox-mcp-plus==0.7.5"],
      "env": {
        "PROXMOX_HOST": "<YOUR_PROXMOX_HOST>",
        "PROXMOX_USER": "<YOUR_PROXMOX_USER>",
        "PROXMOX_TOKEN_NAME": "<YOUR_PROXMOX_TOKEN_NAME>",
        "PROXMOX_TOKEN_VALUE": "<YOUR_PROXMOX_TOKEN_VALUE>",
        "PROXMOX_PORT": "8006",
        "PROXMOX_VERIFY_SSL": "true"
      }
    }
  }
}
```

Alternatively, install into a Python environment via `pip install proxmox-mcp-plus==0.7.5` and run `proxmox-mcp-plus`. Use `MCP_TOOL_ALLOWLIST` or `PROXMOX_MCP_CONFIG` to restrict exposed tools.
