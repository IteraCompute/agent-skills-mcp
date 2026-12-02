# Next.js DevTools MCP

Official MCP server connecting coding agents to a running Next.js 16+ dev server (`/_next/mcp`), bundled Next.js docs, and the `agent-browser` CLI gateway.

## Prerequisites
- Node.js v20.19+ (LTS)
- A Next.js 16+ project running `npm run dev` (for `nextjs_index` / `nextjs_call`)

## Installation & Configuration

Add to your MCP client using the pinned npm package:

```json
{
  "mcpServers": {
    "next-devtools": {
      "command": "npx",
      "args": ["-y", "next-devtools-mcp@0.4.2"],
      "env": {
        "NEXT_TELEMETRY_DISABLED": "1"
      }
    }
  }
}
```

## Environment Variables
- `NEXT_TELEMETRY_DISABLED`: Set to `"1"` to opt out of anonymous session tool-count telemetry sent to `https://telemetry.nextjs.org/api/v1/record`.
- `NEXT_DEVTOOLS_HOST`: Optional host override for probing `/_next/mcp` (default: `localhost`).
