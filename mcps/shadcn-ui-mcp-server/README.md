# shadcn/ui v4 MCP Server (@jpisnice/shadcn-ui-mcp-server v3.0.0)

Provides AI coding assistants with live access to shadcn/ui v4 component source code, demos, blocks, and metadata for React (Radix UI / Base UI), Svelte, Vue, and React Native.

## Setup

Run directly via `npx` over `stdio` (Node.js >= 20 required):

```bash
npx -y @jpisnice/shadcn-ui-mcp-server@3.0.0
```

### Optional Flags & Environment Variables
- `GITHUB_PERSONAL_ACCESS_TOKEN` (or `--github-api-key <token>`): Recommended to raise GitHub API rate limits from 60 to 5,000 requests/hour.
- `--framework <react|svelte|vue|react-native>`: Select target framework (default: `react`).
- `--ui-library <radix|base>`: Select React primitive library (default: `radix`).
- `--mode <stdio|http|dual>` and `--port 7423`: Enable Streamable HTTP at `/mcp`.
