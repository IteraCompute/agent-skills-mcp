# ReVa (Reverse Engineering Assistant) MCP Setup

ReVa provides a Ghidra extension and a Python CLI stdio bridge (`mcp-reva`, v3.0.0) for headless and GUI-assisted reverse engineering.

## Prerequisites

- **Ghidra 12.0+** (`GHIDRA_INSTALL_DIR` environment variable set)
- **Java 21** (or **Java 25** for Ghidra 12.2+)
- **Python 3.10+** and `uv` (`pip install uv` or `brew install uv`)

## Headless Stdio Configuration (`uvx`)

```json
{
  "mcpServers": {
    "reva": {
      "command": "uvx",
      "args": ["--from", "reverse-engineering-assistant==3.0.0", "mcp-reva"],
      "env": {
        "GHIDRA_INSTALL_DIR": "/path/to/ghidra"
      }
    }
  }
}
```

To disable PyGhidra scripting tools, add `"--disable-tool-group"`, `"scripting"` to `args`.

## Assistant (GUI) Mode

Install the ReVa Ghidra extension from GitHub Releases (or build with `gradle install`), enable `ReVa Application Plugin` and `ReVa Plugin`, and connect your Streamable HTTP MCP client to `http://localhost:8080/mcp/message`.
