# pRESTd MCP Server Setup

`prest` (`prest/prest` `v2.6.0`) is an open-source Go server delivering instant REST and a **read-only Model Context Protocol (MCP) HTTP endpoint (`/_mcp`)** for **PostgreSQL 9.5+** and **MySQL 8.0.19+**, honoring pREST authentication, ACL exposure rules, and SQL dialect isolation.

## Prerequisites

- **Docker** (or Go `prestd` binary `v2.6.0`) and a target **PostgreSQL** or **MySQL 8.0.19+** database.
- Run `prestd` locally with authentication enabled (`PREST_AUTH_ENABLED=true`, `PREST_JWT_KEY=...`) or bind strictly to `127.0.0.1`:

```bash
docker run --rm -p 127.0.0.1:3000:3000 \
  -e PREST_PG_URL="postgres://USER:PASSWORD@host.docker.internal:5432/DBNAME?sslmode=disable" \
  -e PREST_AUTH_ENABLED=true \
  -e PREST_JWT_KEY="YOUR_JWT_SECRET" \
  prest/prest:v2.6.0
```

## Configuration (HTTP / JSON-RPC `/_mcp`)

```json
{
  "mcpServers": {
    "prest-mcp": {
      "url": "http://127.0.0.1:3000/_mcp",
      "headers": {
        "Authorization": "Bearer YOUR_PREST_JWT_TOKEN"
      }
    }
  }
}
```

## Available Read-Only MCP Tools

- `prest.list_databases` — List configured database aliases or allowed databases.
- `prest.list_schemas` — List accessible schemas within a database.
- `prest.list_tables` — List accessible tables and views.
- `prest.describe_table` — Inspect table columns, nullability, data types, and defaults.
- `prest.select_table` (and per-table `prest.select.<db>.<schema>.<table>` tools) — Read-only `SELECT` queries capped at `100` rows per request with explicit filters, column projection, and ordering.

## Security Notes

- Keep `auth.enabled = true` (`PREST_AUTH_ENABLED=true`) and configure `[expose]` / table ACL rules before exposing `/_mcp` beyond `127.0.0.1`.
- OpenTelemetry (`[otel]`) is **opt-in and disabled by default** (`telemetry/otel.go` fails closed with zero outbound connections unless an OTLP endpoint is explicitly configured).
