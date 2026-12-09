# Rust Blender MCP Setup

`@el4cteo/rust-blender-mcp` (`0.5.5`, also published on crates.io as `rust-blender-mcp`) is a high-performance Rust MCP server for Blender 4.2+ communicating over a native bridge loaded inside Blender, providing 21 typed tools for modeling, materials, UVs, baking, animation, Poly Haven assets, rendering, and transactional undo/rollback.

## Prerequisites

- **Blender** 4.2 or newer (Blender 5.0+ required for `render action=post` compositor post-processing)
- **Node.js** `>=18` (for `npx @el4cteo/rust-blender-mcp@0.5.5`), or **Rust/Cargo** (`cargo install rust-blender-mcp --version 0.5.5`)

## One-Time Blender Extension Install

Install and enable the native bridge extension inside Blender before starting your MCP client:

```bash
npx -y @el4cteo/rust-blender-mcp@0.5.5 install
npx -y @el4cteo/rust-blender-mcp@0.5.5 doctor
```

## Configuration

```json
{
  "mcpServers": {
    "blender": {
      "command": "npx",
      "args": ["-y", "@el4cteo/rust-blender-mcp@0.5.5"],
      "env": {
        "BMCP_EXEC": "guarded"
      }
    }
  }
}
```

### Security & Runtime Options

- `BMCP_EXEC` (`--exec`): `off`, `guarded` (default), or `full`. Use `off` to disable arbitrary Python `exec` entirely and rely exclusively on the typed tools.
- `BMCP_READ_ONLY` (`--read-only`): Set to `true` to refuse all scene mutations and file writes.
- `BLENDER_PATH` (`--blender`): Explicit path to the Blender executable if not auto-discovered.
- Remote TCP bridge (`BMCP_TCP_LISTEN` / `BMCP_CONNECT` / `BMCP_TOKEN`): Keep bound strictly to `127.0.0.1` and tunnel over SSH because the auth token is sent without TLS.

## Available Tools

- **Inspect & See**: `scene`, `inspect`, `look`, `measure`
- **Build & Modify**: `object`, `modifier`, `mesh_edit`, `set`
- **Shading & Assets**: `material`, `nodes`, `uv`, `bake`, `assets` (Poly Haven CC0)
- **Animation & Rendering**: `animate`, `stage`, `render`
- **Files, Sessions & Batching**: `file`, `undo`, `session`, `exec`, `batch`
