# Neovim MCP Server Setup

Connects MCP clients to a running Neovim instance using `@modelcontextprotocol/sdk` and the official `neovim` Node client (`mcp-neovim-server@0.5.5`).

## Prerequisites

Start Neovim with a listen socket:

```bash
nvim --listen /tmp/nvim
```

## Installation & Run

```bash
npx -y mcp-neovim-server@0.5.5
```

## Environment Variables

- `NVIM_SOCKET_PATH`: Path to the Neovim RPC socket (default `/tmp/nvim`).
- `ALLOW_SHELL_COMMANDS`: Keep `"false"` (default) to block `!` shell execution via `vim_command`; set `"true"` only if explicitly needed.
