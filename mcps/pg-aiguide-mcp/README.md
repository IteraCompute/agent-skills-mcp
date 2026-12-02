# pg-aiguide MCP Server Setup

PostgreSQL documentation semantic search and curated best-practice skills (`@tigerdata/pg-aiguide@0.6.1`, Apache-2.0).

## Option 1: Hosted Public Endpoint (Easiest)
Connect directly to TigerData's hosted Streamable HTTP server:
```json
{
  "mcpServers": {
    "pg-aiguide": {
      "url": "https://mcp.tigerdata.com/docs"
    }
  }
}
```

## Option 2: Self-Hosted Stdio Server (`@tigerdata/pg-aiguide@0.6.1`)
Requires a PostgreSQL instance with `pgvector` and `pg_textsearch` extensions, plus an `OPENAI_API_KEY` (or `OPENROUTER_API_KEY`) for semantic embeddings.

### Environment Variables
- `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD`: PostgreSQL connection parameters.
- `DB_SCHEMA`: Target schema name (default `docs`).
- `OPENAI_API_KEY` / `OPENROUTER_API_KEY`: API key for embedding queries.
- `DISABLE_MCP_SKILLS`: Set to `1` to disable `view_skill` and skill prompt templates.
