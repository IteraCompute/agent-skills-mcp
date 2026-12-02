# Elasticsearch / OpenSearch MCP Server Setup

FastMCP server (`elasticsearch-mcp-server==2.1.9`) for Elasticsearch (7.x–9.x) and OpenSearch index, document, alias, analyzer, and cluster operations.

## Installation

Run with pinned `uvx` (or `opensearch-mcp-server==2.1.9` for OpenSearch):

```bash
uvx elasticsearch-mcp-server==2.1.9
```

## Configuration

- `ELASTICSEARCH_HOSTS` / `OPENSEARCH_HOSTS`: Comma-separated cluster URLs (default `https://localhost:9200`).
- `ELASTICSEARCH_API_KEY` (recommended) or `ELASTICSEARCH_USERNAME` / `ELASTICSEARCH_PASSWORD`.
- `VERIFY_CERTS`: Set to `true` in production (defaults to `false`).
- `DISABLE_HIGH_RISK_OPERATIONS`: Set to `true` to disable write/delete tools.
- `MCP_API_KEY`: Bearer token required when running `sse` or `streamable-http` transports.
