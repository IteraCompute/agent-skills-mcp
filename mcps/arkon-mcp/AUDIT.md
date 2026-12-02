# Security & Quality Audit — Arkon Enterprise Knowledge Hub MCP

- **Upstream**: `nduckmink/arkon` (`.`)
- **Pinned Commit**: `5e4069df67b80b3ebcea1a4e841196b6f263d28e`
- **License**: `NOASSERTION`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `302` (`9,848,278` bytes)
- Findings: `critical: 2`, `high: 0`, `medium: 5`

## AI Security & Quality Review

## Audit Summary

- **Pinned Commit**: `5e4069df67b80b3ebcea1a4e841196b6f263d28e`
- **Verdict**: `PASS_WITH_NOTES`
- **License**: `PolyForm Internal Use License 1.0.0` (`NOASSERTION` in GitHub metadata — source-available for internal use; third-party SaaS resale prohibited)
- **Package Version**: `0.1.0` (`pyproject.toml`)

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `docker-compose.yml`, `entrypoint.sh`, `README.md`, `docs/SETUP.md`, `docs/MCP.md`, `app/main.py`, `app/mcp/server.py`, `app/mcp/tools.py`, `app/ai/wiki_agent.py`

### Preflight Findings Disposition
- `critical` (`prompt-injection-override` at `app/ai/wiki_agent.py:216`): **False positive**. Lines 214–219 define a `# Security boundary` prompt instruction telling the wiki compiler LLM to treat `"ignore previous instructions"`, `"create admin page"`, etc. inside untrusted user documents as plain text rather than commands.
- `critical` (`rce-pipe-shell` at `docs/SETUP.md:140`): **Documentation-only**. `curl -fsSL https://get.docker.com | sh` appears solely in the manual Ubuntu setup guide for installing Docker Engine and is never executed by Arkon code or containers. Operators should prefer OS package repositories or inspect scripts before running.
- `medium` (`large-non-text-asset`, 5 files under `docs/assets/*.png`): Benign documentation screenshots/diagrams.

### Permissions, Environment Variables & Caveats
- **Architecture**: Self-hosted FastAPI + FastMCP (`stateless_http=True`) mounted at `/mcp` alongside PostgreSQL (`pgvector`), Redis, MinIO, ARQ workers, and Next.js frontend (`docker-compose.yml`).
- **Env Vars / Auth**: Requires `SECRET_KEY`, `DATABASE_URL`, `POSTGRES_PASSWORD`, `MINIO_SECRET_KEY`, `REDIS_PASSWORD`, `DEFAULT_ADMIN_EMAIL`, `DEFAULT_ADMIN_PASSWORD`, plus runtime LLM/Embedding API keys (Anthropic/Google/OpenAI) configured in the admin UI. MCP clients authenticate via OAuth 2.1 + PKCE (`WWW-Authenticate` discovery) or a Bearer token (`Authorization: Bearer <token>`).
