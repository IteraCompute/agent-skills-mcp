# Hugging Face Official MCP Server Setup

Official Hugging Face MCP server (`@llmindset/hf-mcp-server@0.5.3`) providing Hub search, model/dataset/paper access, Spaces invocation, and Jobs tools.

## Local STDIO Installation

Run with pinned `npx`:

```bash
npx -y @llmindset/hf-mcp-server@0.5.3
```

Or run via Docker:

```bash
docker run --rm -p 3000:3000 ghcr.io/evalstate/hf-mcp-server:latest
```

## Environment Variables

- `DEFAULT_HF_TOKEN` (or `HF_TOKEN`): Hugging Face token for authenticated Hub access, Spaces, and Jobs (leave unset for anonymous read-only access).
- `TRANSPORT`: `stdio` or `streamableHttpJson` (default for Docker).
