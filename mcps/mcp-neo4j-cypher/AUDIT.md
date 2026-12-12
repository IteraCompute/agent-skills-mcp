# Security & Quality Audit — Neo4j Cypher MCP Server

- **Upstream**: `neo4j-contrib/mcp-neo4j` (`servers/mcp-neo4j-cypher`)
- **Pinned Commit**: `1c7ad0793b5f06b42b9c44f855c23eb2064c3bb7`
- **License**: `MIT` (`LICENSE.txt`)
- **Category**: `database-storage`
- **Audit Date**: `2026-12-12`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Subdirectory scanned (`servers/mcp-neo4j-cypher`): `25` files (`696,555` bytes) — `critical: 0`, `high: 0`, `medium: 0`, `info: 0`
- Monorepo root scanned (`.staging/mcp-neo4j`): `131` files (`6,764,776` bytes) — `critical: 4` (all 4 located exclusively in `.github/workflows/pr-*.yml` CI files running `curl -LsSf https://astral.sh/uv/install.sh | sh`, not in runtime package code or READMEs).

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `1c7ad0793b5f06b42b9c44f855c23eb2064c3bb7` (`neo4j-contrib/mcp-neo4j`, MIT)  
**Package / Version:** `mcp-neo4j-cypher==0.6.0` (verified on PyPI)

### Inspected Files
- `servers/mcp-neo4j-cypher/pyproject.toml`, `server.json`, `Dockerfile`, `README.md`
- `servers/mcp-neo4j-cypher/src/mcp_neo4j_cypher/__init__.py` (58 lines)
- `servers/mcp-neo4j-cypher/src/mcp_neo4j_cypher/server.py` (349 lines)
- `servers/mcp-neo4j-cypher/src/mcp_neo4j_cypher/utils.py` (413 lines)
- Repo root `README.md` and `LICENSE.txt`

### Findings & Security Disposition
- **Runtime security controls:** `read_neo4j_cypher` runs `EXPLAIN <query>` via `_is_write_query` (`server.py:31-39,196`) and rejects write queries (`"w"` in `summary.query_type`). Supports `--read-only` / `NEO4J_READ_ONLY=true` to disable `write_neo4j_cypher` completely. HTTP/SSE transports enable `TrustedHostMiddleware` defaulting to `["localhost", "127.0.0.1"]` (`utils.py:247`) to mitigate DNS rebinding.
- **Dependencies:** `fastmcp>=2.10.5,<2.14`, `neo4j>=5.26.0`, `pydantic>=2.10.1`, `tiktoken>=0.11.0`; hatchling build backend with no custom install scripts.
- **No undisclosed telemetry:** No analytics SDKs or third-party outbound calls beyond the configured `NEO4J_URI`.
- **Required permissions / env vars:** Requires `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`; optional `NEO4J_DATABASE`, `NEO4J_READ_ONLY`, `NEO4J_READ_TIMEOUT`, `NEO4J_RESPONSE_TOKEN_LIMIT`, `NEO4J_SCHEMA_SAMPLE_SIZE`.
- **Notes & Caveats:**
  - `write_neo4j_cypher` is enabled upstream by default when `NEO4J_READ_ONLY` is unset; our `mcp.json` sets `"NEO4J_READ_ONLY": "true"` by default and recommends binding a least-privilege Neo4j user.
  - `get_neo4j_schema` requires the Neo4j APOC plugin (`apoc.meta.schema`).
  - Upstream README notes Neo4j Labs servers are actively developed without formal product SLA guarantees (for enterprise SLA support, Neo4j also maintains `neo4j/mcp`).
