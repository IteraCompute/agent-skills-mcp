# Security & Quality Audit — Grafana MCP Server

- **Upstream**: `grafana/mcp-grafana` (`.`)
- **Pinned Commit**: `ddd197743dbe597849c73bdded8bdcd74d1aba62` (`v2.5.0`)
- **License**: `Apache-2.0`
- **Category**: `monitoring-observability`
- **Audit Date**: `2026-12-03`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `833` (`14,711,270` bytes across staged upstream repository)
- Upstream raw findings: `critical: 3`, `high: 5`, `medium: 5` (all disposed as benign / test / build-script findings; committed `mcps/grafana-mcp/` config package has `0` findings)

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `ddd197743dbe597849c73bdded8bdcd74d1aba62` (`v2.5.0`)
- **Inspected Files**: `go.mod`, `README.md`, `cmd/mcp-grafana/main.go`, `usagestats/mode.go`, `usagestats/reporter.go`, `tools/notebooks.go`, `tools/dbo11y_contract_test.go`, `.github/workflows/release.yml`
- **Preflight Findings Disposition**:
  - `critical` (`prompt-injection-override`) at `tools/dbo11y_contract_test.go:218`: Verified unit test asserting that `Dbo11yRecommendation.nextSteps()` **rejects** unsafe `server_id` inputs including `"ignore previous instructions"`, path traversal (`"../etc"`), and zero-width characters (`"a\u200bb"`).
  - `critical` (`prompt-injection-silent-exfil`) at `tools/notebooks.go:693` and `tools/notebooks_unit_test.go:909`: Verified code comments explaining Scenes URL timestamp parsing (`"would be silently read as epoch 2026ms"`), not executable instructions.
  - `high` (`suspicious-exfil-endpoint` at `testdata/alertmanager.yml:25`, `unicode-zero-width` at `tools/dbo11y_contract_test.go:218,221,246` and `ui/mcp-apps/dist/app.html:135`): Test fixtures/defense test cases and compiled UI bundle; no hidden prompt smuggling.
  - `medium` (`shell-exec-call` in `.claude-plugin/install-binary.mjs`, `scripts/build-mcpb.mjs`, `ui/mcp-apps/harness/*`): Build, packaging, and local dev-harness scripts only, not executed by the server runtime.
- **Telemetry & Network Behavior**:
  - `usagestats/mode.go` and `usagestats/reporter.go` send bounded anonymous usage reports (session UUID, version, transport, tool names/counts — never Grafana URLs, credentials, or tool arguments) to `https://stats.grafana.org/mcp-grafana-usage-report` by default.
  - `mcps/grafana-mcp/mcp.json` explicitly sets `GRAFANA_USAGE_STATS=disabled` and `DO_NOT_TRACK=1` to disable all outbound telemetry.
- **Permissions, Env Vars & Caveats**:
  - Requires `GRAFANA_URL` and `GRAFANA_SERVICE_ACCOUNT_TOKEN` (use a read-only service account or pass `--disable-write` when write operations are not needed).
  - Pinned to Docker image `grafana/mcp-grafana:v2.5.0` in `-t stdio` mode (`uvx mcp-grafana` on PyPI was still at `2.2.0` at audit time). Avoid running networked SSE/HTTP modes without `MCP_GRAFANA_SERVER_TOKEN` caller authentication.
