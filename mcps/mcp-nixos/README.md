# MCP-NixOS Setup

**MCP-NixOS** (`v3.1.1`) queries live NixOS packages, configuration options, Home Manager, nix-darwin, Nixvim, NVF, FlakeHub, Noogle, and NixHub version history without requiring Nix to be installed locally.

## Running with `uvx` (Recommended)

```json
{
  "mcpServers": {
    "nixos": {
      "command": "uvx",
      "args": ["mcp-nixos==3.1.1"]
    }
  }
}
```

## Alternative: `pip` or Docker

```bash
pip install mcp-nixos==3.1.1
mcp-nixos
```

Or via Docker:

```bash
docker run --rm -i ghcr.io/utensils/mcp-nixos:3.1.1
```

Optional environment variables for HTTP transport: `MCP_NIXOS_TRANSPORT=http`, `MCP_NIXOS_HOST=127.0.0.1`, `MCP_NIXOS_PORT=8000`.
