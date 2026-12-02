# MCP Server Bash SDK (v0.3.0)

Lightweight MCP server SDK and runnable servers (`moviemcpserver.sh`, `examples/gitserver.sh`, `examples/weatherserver.sh`, `examples/fileserver.sh`) implemented in pure Bash targeting MCP `2026-07-28`.

## Prerequisites

- Bash 3.2+
- `jq` (`brew install jq` / `apt install jq`)
- `socat` or `nc` (optional, for `--http` transport)

## Setup

```bash
git clone https://github.com/muthuishere/mcp-server-bash-sdk.git
cd mcp-server-bash-sdk
chmod +x mcpserver_core.sh mcpserver_http.sh moviemcpserver.sh
```

Configure your MCP `2026-07-28`-compatible client to invoke `/path/to/mcp-server-bash-sdk/moviemcpserver.sh` over stdio.
