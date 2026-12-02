# Security & Quality Audit — Elasticsearch / OpenSearch MCP Server

- **Upstream**: `cr7258/elasticsearch-mcp-server` (`.`)
- **Pinned Commit**: `893fa137d90ec0c67f6f9b43490d4275577517bb`
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `120` (`887,612` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `893fa137d90ec0c67f6f9b43490d4275577517bb`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `README.md`, `src/__init__.py`, `src/server.py`, `src/auth.py`, `src/version.py`, `src/clients/__init__.py`, `src/clients/proxy.py`
- **Preflight Disposition**:
  - `1 high` (`compiled-binary-file`): `mcp_client/spring-ai/gradle/wrapper/gradle-wrapper.jar` (43,705 bytes) is a standard Gradle wrapper binary inside the companion Java Spring AI example client directory, unused by the Python MCP server.
- **Required Permissions / Env Vars**: `ELASTICSEARCH_HOSTS` / `OPENSEARCH_HOSTS`, `ELASTICSEARCH_API_KEY` or `ELASTICSEARCH_USERNAME`/`ELASTICSEARCH_PASSWORD` (or `OPENSEARCH_*`, or `*_CLUSTERS`/`*_CLUSTERS_FILE`), optional `MCP_API_KEY` for HTTP/SSE Bearer auth, `VERIFY_CERTS`, `DISABLE_HIGH_RISK_OPERATIONS`.
- **Caveats**: `VERIFY_CERTS` defaults to `false` for local development—set `VERIFY_CERTS=true` in production. For HTTP/SSE transports, always configure `MCP_API_KEY` to avoid unauthenticated network access; set `DISABLE_HIGH_RISK_OPERATIONS=true` for read-only operation.
