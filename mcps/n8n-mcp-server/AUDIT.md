# Security & Quality Audit — n8n MCP Server

- **Upstream**: `leonardsellem/n8n-mcp-server` (`.`)
- **Pinned Commit**: `3b97d467ae076564afd2a597a8e986463c227153`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `93` (`677,147` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Audit Summary (`leonardsellem/n8n-mcp-server`)

- **Pinned Commit**: `3b97d467ae076564afd2a597a8e986463c227153`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `Dockerfile`, `smithery.yaml`, `README.md`, `run-tests.js`, `src/index.ts`, `src/config/environment.ts`, `src/config/server.ts`, `src/api/n8n-client.ts`.

### Preflight Finding Disposition
- **`high` `npm-lifecycle-hook` (`package.json:1`)**: `"prepare": "npm run build"` executes `tsc && chmod +x build/index.js` to compile TypeScript sources. Standard benign build hook.
- **`medium` `shell-exec-call` (`run-tests.js:8`)**: Imports `spawn` from `child_process` solely to launch local `node_modules/.bin/jest` for ESM unit tests; not executed by the MCP server runtime.

### Permissions, Env Vars & Caveats
- **Capabilities**: Connects via stdio (`StdioServerTransport`) to an n8n instance's REST API (`/api/v1`) to list, read, create, update, delete, activate/deactivate workflows, manage executions, and trigger webhooks.
- **Required Env Vars**: `N8N_API_URL` (e.g., `http://localhost:5678/api/v1`) and `N8N_API_KEY`.
- **Optional Env Vars**: `N8N_WEBHOOK_USERNAME`, `N8N_WEBHOOK_PASSWORD`, `DEBUG`.
- **Caveats**: Startup checks n8n API connectivity (`checkConnectivity()`) and exits if `N8N_API_URL` / `N8N_API_KEY` are missing or unreachable. Granting an API key enables workflow mutation/deletion on the target n8n instance.
