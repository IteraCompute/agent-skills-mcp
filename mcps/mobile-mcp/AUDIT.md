# Security & Quality Audit — Mobile MCP

- **Upstream**: `mobile-next/mobile-mcp` (`.`)
- **Pinned Commit**: `d1e946953e533dfa047932b2b1b998fe944323e7`
- **License**: `Apache-2.0`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `100` (`2,502,158` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 6`

## AI Security & Quality Review

## Security Audit Report: `mobile-mcp`

- **Verdict**: `PASS_WITH_NOTES`
- **Repository**: `mobile-next/mobile-mcp`
- **Pinned Commit**: `d1e946953e533dfa047932b2b1b998fe944323e7`
- **Version**: `1.0.21` (per `CHANGELOG.md`; `package.json` carries `"0.0.1"` dev placeholder, `server.json` uses `{{VERSION}}`)

### Inspected Files
- `package.json`, `package-lock.json`, `Dockerfile`, `server.json`, `smithery.yaml`, `mcp.json`, `manifest.json`, `CHANGELOG.md`, `README.md`
- `src/index.ts`, `src/server.ts`, `src/mobilecli.ts`, `src/android.ts`, `src/ios.ts`, `src/iphone-simulator.ts`, `scripts/verify-streamable-http.mjs`

### Preflight Findings Disposition
1. **`high` (`npm-lifecycle-hook`) in `package.json`**: `"prepare": "husky"` is a standard developer git-hook setup (`husky` in `devDependencies`; `Dockerfile` passes `--ignore-scripts`). Not executed as a runtime exploit.
2. **`medium` (`shell-exec-call`) in `src/android.ts`, `src/ios.ts`, `src/iphone-simulator.ts`, `src/mobilecli.ts`, `src/server.ts`, `scripts/verify-streamable-http.mjs`**: All subprocess calls use `execFileSync`/`spawn` with explicit argument arrays (no shell string concatenation) and input validation (`validatePackageName`, `validateLocale`, `validateOutputPath` with symlink checks, `validateZipPaths` against Zip Slip).

### Required Permissions, Env Vars & Caveats
- **Prerequisites**: Node.js `>=20`, Android SDK (`adb`) and/or Xcode (`xcrun simctl`) / `go-ios` + WebDriverAgent.
- **Telemetry**: Sends anonymous launch/tool telemetry to PostHog and Scarf by default; disable with `MOBILEMCP_DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` (disclosed in `README.md`).
- **HTTP Auth & Cloud**: Streamable HTTP mode (`--listen`) warns and accepts unauthenticated requests unless `MOBILEMCP_AUTH` is set. Optional remote device tools (`mobile_login_to_cloud_provider`, `mobile_allocate_remote_device`) connect to Mobile Next Cloud.
