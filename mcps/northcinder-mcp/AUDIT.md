# Security & Quality Audit — NorthCinder MCP Shopping Agent

- **Upstream**: `cinderline/northcinder` (`.`)
- **Pinned Commit**: `d1343096a7afff58e0aee4fbf608daf2fa28dc03`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `427` (`5,137,211` bytes)
- Findings: `critical: 14`, `high: 0`, `medium: 33`

## AI Security & Quality Review

## Audit Summary

- **Candidate**: `northcinder-mcp` (`cinderline/northcinder`)
- **Pinned Commit**: `d1343096a7afff58e0aee4fbf608daf2fa28dc03`
- **Verdict**: `PASS`

### Inspected Files
- `package.json`, `README.md`, `northcinder/package.json`, `northcinder/README.md`, `northcinder/bin/northcinder.js`, `northcinder/test/launcher.test.mjs`
- `client/package.json`, `client/src/main.ts`, `client/src/config.ts`, `client/src/init-main.ts`
- `client/test/decision-evidence-tools.test.ts`, `client/test/server.test.ts`

### Preflight Findings Disposition
- **Critical (`prompt-injection-override`)** in `client/test/decision-evidence-tools.test.ts` and `client/test/server.test.ts` (14 findings): Defensive security unit tests verifying that NorthCinder rejects instruction-bearing evidence and strips hostile provider RPC strings before they can reach MCP structured output or audit logs.
- **Medium (`shell-exec-call`)**: Build script (`esbuild`), test suites (`launcher.test.mjs`, `mcpb.test.ts`), and `client/src/init-main.ts` (smoke-checking the local stdio server during `northcinder init`).

### Permissions, Env Vars & Caveats
- Local mode (`NORTHCINDER_MODE=local`) runs keyless in a single process over an ephemeral loopback port; no cloud account or publisher endpoint exists.
- Strictly rejects raw payment card PAN/CVV env vars (`NORTHCINDER_CARD*`/`PAN`/`CVV`) and requires single-use signed buyer authorization before any checkout.
- Optional envs: `NORTHCINDER_CONFIG_DIR`, `NORTHCINDER_UI` (`0` to disable local approval UI), `NORTHCINDER_ACP_MERCHANTS`, `NORTHCINDER_ACP_PAYMENT_TOKEN` (opaque delegated token only), and `NORTHCINDER_MODE=self-hosted` with `NORTHCINDER_SERVICE_URL` + `NORTHCINDER_CLIENT_KEY`.
