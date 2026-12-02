# Ref Tools MCP (v3.0.3)

Token-efficient documentation search and URL-to-Markdown reader for coding agents across public APIs, libraries, GitHub repos, and private Ref resources.

## Run with npx
```bash
npx -y ref-tools-mcp@3.0.3
```

## Environment Variables
- `REF_API_KEY` (required): API key from `https://ref.tools/keys`.
- `REF_URL` (optional): Override API base URL (defaults to `https://api.ref.tools`).
- `TRANSPORT` (optional): Set to `http` to run Streamable HTTP on `PORT` (default `8080`) instead of `stdio`.
