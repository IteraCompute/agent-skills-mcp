# Taiwan Legal RAG MCP Setup

Hosted Streamable HTTP MCP server (`io.github.aa0101181514/tw-legal-rag`) for semantic search over 22M+ Taiwan court judgments, statutes, and administrative interpretations with citation whitelists.

## Remote MCP Configuration

Add the hosted Streamable HTTP endpoint to your MCP client:

```json
{
  "mcpServers": {
    "tw-legal-rag": {
      "type": "streamable-http",
      "url": "https://tlr.dr-legal.com.tw/mcp"
    }
  }
}
```

On first connection, complete OAuth sign-in with a free Dr.Legal account (no API key required for MCP).

## Optional Local CLI

Install the companion CLI pinned to `2.3.4`:

```bash
pip install twlegalrag==2.3.4
```

Note: Queries are transmitted to `https://tlr.dr-legal.com.tw`; avoid submitting confidential client details.
