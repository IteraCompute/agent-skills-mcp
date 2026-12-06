# Security & Quality Audit — Nightingale (n9e) MCP Server

- **Upstream**: `ccfos/nightingale` (`.`)
- **Pinned Commit**: `16325ddd4d76f606a218165859c68809eaf933ca` (latest `main`; `/mcp` Streamable HTTP handler also verified present in release `v9.4.0` at `1b35922a4c304f631c9d8cc5149a289ab26c2f61`)
- **License**: `Apache-2.0` (verified via upstream `LICENSE`)
- **Category**: `monitoring-observability`
- **Audit Date**: `2026-12-06`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Config package (`mcps/nightingale/`): `critical: 0`, `high: 0`
- Upstream `aiagent/a2a/` (`14` files, `131,780` bytes): `critical: 0`, `high: 0`, `medium: 0`, `info: 0`
- Upstream `aiagent/` full subtree (`293` files, `2,598,141` bytes): `critical: 3`, `high: 2`, `medium: 0`, `info: 0` — all inspected and verified non-malicious (not executed by `/mcp` endpoint):
  - `[CRITICAL] prompt-injection-override` (`aiagent/prompts/native_system.md:31`): defensive anti-injection instruction warning the built-in agent to treat `[UNTRUSTED SKILL OUTPUT ...]` as inert data.
  - `[CRITICAL] rce-pipe-shell` (`aiagent/skill/embedded/builtin/modify-task-tpl/SKILL.md:261`): explicit command-generation **blacklist** forbidding `curl ... | sh` / `wget ... -O - | bash`.
  - `[CRITICAL] rce-pipe-shell` (`aiagent/skill/embedded/builtin/categraf-deploy-guide/SKILL.md:49`): documentation snippet for deploying the Categraf collector from the administrator's own `N9E_HOST:17000` server.
  - `[HIGH] suspicious-exfil-endpoint` (`aiagent/skill/embedded/builtin/notify-rule-copilot/reference.md:46,48`): example placeholder Discord/Slack alert-notification webhook URLs in alerting docs.

## Line-by-Line Inspection Notes

Inspected `mcp.json`, `doc/api/mcp-server.md`, `aiagent/a2a/mcp.go` (lines 1–365), `center/router/router_mcp_oauth.go` (lines 1–350), `go.mod` (`github.com/n9e/n9e-mcp-server v0.2.0`), `LICENSE`, and all flagged `aiagent/` files:

1. **Authentication & RBAC Enforcement**:
   - `NewMCPHandler` (`aiagent/a2a/mcp.go:96-141`) rejects unauthenticated requests with HTTP `401` unless `X-User-Token` or `Authorization: Bearer` is present, and dispatches every tool call via an in-process `inProcRoundTripper` back through Nightingale's `tokenAuth` and RBAC/business-group middleware (`mcp.go:259-312`).
   - Built-in OAuth 2.1 Authorization Server (`center/router/router_mcp_oauth.go`) uses HKDF-SHA256 derived signing keys separate from session JWTs, PKCE (`S256`), Redis one-time code guards, and enforces `http`/`https`-only `redirect_uris` on Dynamic Client Registration (`router_mcp_oauth.go:304-310`).
2. **Safe Defaults & Resource Bounds (`PASS_WITH_NOTES`)**:
   - Write tools (`create`/`update`/`delete`) are disabled by default (`MCPEnableWriteTools = false`, `doc/api/mcp-server.md:56`); toolsets can be allowlisted via `MCPToolsets`, and unknown toolset names fail closed (`resolveToolsets`, `mcp.go:143-179`).
   - Internal API responses are bounded to `64 MiB` (`mcpMaxInternalResponseBytes`, `mcp.go:320`) to prevent unbounded memory buffering.
   - Note: `mcp.json` uses `${N9E_MCP_URL}` and `${N9E_TOKEN}` placeholders; always use HTTPS for non-localhost Nightingale deployments.
3. **License Compliance**: Permissive `Apache-2.0` license verified in repository root `LICENSE`.

## Required Capabilities

- Network access to a self-hosted Nightingale (`n9e`) server (`N9E_MCP_URL`) and a valid personal token (`N9E_TOKEN`) or OAuth 2.1 credential.
