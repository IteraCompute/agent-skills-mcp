# Security & Quality Audit — Secure MCP Tunnel Client & Tunnel MCP

- **Upstream**: `openai/tunnel-client` (`.`)
- **Pinned Commit**: `e01c2550902190c4cdebe2cb0b0b2d18616f0d6c`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `732` (`12,477,588` bytes)
- Findings: `critical: 10`, `high: 5`, `medium: 5`

## AI Security & Quality Review

### Audit Summary (`tunnel-client-mcp`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `e01c2550902190c4cdebe2cb0b0b2d18616f0d6c`
- **Upstream**: `openai/tunnel-client` (Go `tunnel-client` `0.0.22-dev`, bundled `tunnel-mcp` plugin/MCP server `v0.1.7`, Apache-2.0)

#### Inspected Files
- `README.md`, `go.mod`, `pkg/version/VERSION`, `pkg/adminui/codex.go`, `docs/assistantkb_test.go`, `plugins/bundle_test.go`
- `plugins/tunnel-mcp/.codex-plugin/plugin.json`, `plugins/tunnel-mcp/.mcp.json`, `plugins/tunnel-mcp/README.md`, `plugins/tunnel-mcp/mcp/server.cjs`
- `wrappers/mcp-tunnel-client-proxy/typescript/mcp_tunnel_client_proxy.ts`

#### Preflight Findings Disposition
- **Critical (`prompt-injection-override`, `prompt-injection-conceal`, `hardcoded-secret-token`, 10 findings)**: False positives. `assistantkb_test.go` and `bundle_test.go` assert that prompt-injection strings are *not* echoed; `log_export_test.go` uses dummy `sk-proj-...` strings in `require.NotContains` redaction tests; `pkg/adminui/codex.go` line 292 is an architectural instruction for the Codex bridge UI (`Do not tell the user to connect the browser directly to codex app-server.`).
- **High (`raw-public-ip-url`, `sensitive-credential-path`, 5 findings)**: Unit tests in `channel_transport_factory_test.go`, `discovery_origin_test.go`, and `plugins/tunnel-mcp/mcp/server.test.cjs` testing SSRF blocking (`169.254.169.254`) and AWS credential path redaction.
- **Medium (`shell-exec-call`, 5 findings)**: `spawn`/`spawnSync` invoking the local `tunnel-client` CLI binary in `plugins/tunnel-mcp/mcp/server.cjs` and the TypeScript test wrapper.

#### Permissions, Environment & Caveats
- Requires building or installing the `tunnel-client` Go binary (`TUNNEL_CLIENT_BIN`) and providing `CONTROL_PLANE_API_KEY` / `CONTROL_PLANE_TUNNEL_ID` when connecting to OpenAI Secure MCP Tunnel.
- Not published on npm/PyPI; runs locally from source checkout (`node plugins/tunnel-mcp/mcp/server.cjs --stdio`).
