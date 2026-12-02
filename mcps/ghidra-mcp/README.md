## Setup

1. Install **Ghidra 12.2** and **Java 21+**, then install and enable the matching `GhidraMCP-7.1.0.zip` extension inside Ghidra (**File > Install Extensions** and **Configure > GhidraMCPPlugin**).
2. Install the Python bridge (`ghidra-mcp-bridge==7.1.0`) from the matching GitHub Release wheel via `uv tool install` or run via `uvx` once available on your environment.
3. Point your MCP client at `bridge-mcp-ghidra` and configure `GHIDRA_MCP_URL` (default `http://127.0.0.1:8089`) and `GHIDRA_MCP_AUTH_TOKEN` if authentication is enabled.
