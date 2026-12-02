# MeiGen AI Design MCP Setup

Remote MCP connection bridge (`meigen@4.0.0`, MIT) for `https://www.meigen.ai/api/mcp`. Requires **Node.js 22.19+**.

## Option 1: Direct Streamable HTTP (Recommended)
Configure your MCP client to connect directly to `https://www.meigen.ai/api/mcp` via OAuth.

## Option 2: Stdio Bridge (`meigen@4.0.0`)
Use `npx -y meigen@4.0.0` in stdio-only MCP clients.
- On first connection, a browser OAuth sign-in flow opens (or pass `--oauth` to force OAuth and ignore legacy local keys).
- Legacy API-key auth reads `MEIGEN_API_TOKEN` (`meigen_sk_...`) if set; note that private library and character tools require OAuth, and cloud generation consumes purchased MeiGen credits.
