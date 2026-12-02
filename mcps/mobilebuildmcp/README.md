## Setup

1. Requires **macOS 14.5+**, **Xcode 16.x+**, and **Node.js 18+** (or install via `brew install getsentry/xcodebuildmcp/mobilebuildmcp`).
2. Add the MCP server using `npx -y mobilebuildmcp@2.7.1 mcp` (or `mobilebuildmcp mcp` if installed globally).
3. Set `MOBILEBUILDMCP_SENTRY_DISABLED=true` in `env` if you wish to opt out of runtime error telemetry.
