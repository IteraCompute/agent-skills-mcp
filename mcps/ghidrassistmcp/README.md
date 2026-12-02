# GhidrAssistMCP

Native Ghidra extension implementing an MCP server (`io.modelcontextprotocol.sdk:mcp-core:2.0.1`) with 103 explicit reverse-engineering tools (96 enabled by default) over Streamable HTTP and SSE.

## Prerequisites
- Ghidra 12.0, 12.1, or 12.2 Public
- Java 25 or newer

## Installation
1. Download the `GhidrAssistMCP-3.1.0.zip` matching your Ghidra version from GitHub Releases (or build from source with `GHIDRA_INSTALL_DIR=/path/to/ghidra ./gradlew installExtension`).
2. In Ghidra: **File -> Install Extensions -> Add Extension**, select the ZIP, and restart Ghidra.
3. The server listens locally by default on `127.0.0.1:8080`.

## MCP Client Configuration

```json
{
  "mcpServers": {
    "ghidrassist": {
      "type": "http",
      "url": "http://127.0.0.1:8080/mcp"
    }
  }
}
```

Legacy SSE clients can connect to `http://127.0.0.1:8080/sse`. Keep the server bound to `localhost`/`127.0.0.1`, as no authentication token is enforced.
