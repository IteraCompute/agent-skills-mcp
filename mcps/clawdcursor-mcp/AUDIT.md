# Security & Quality Audit — Clawd Cursor MCP Server

- **Upstream**: `AmrDab/clawdcursor` (`.`)
- **Pinned Commit**: `f1ab0f5ee0a4d8514be40f27b003a61970a50018`
- **License**: `MIT`
- **Category**: `desktop-gui-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `735` (`8,108,085` bytes)
- Findings: `critical: 18`, `high: 8`, `medium: 31`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `f1ab0f5ee0a4d8514be40f27b003a61970a50018`
- **Inspected Files**: `package.json`, `server.json`, `.claude-plugin/plugin.json`, `README.md`, `SKILL.md`, `docs/llms.txt`, `docs/install.sh`, `docs/telemetry.md`, `scripts/verify-install.js`, `scripts/postinstall-native.js`, `native/build.sh`, `src/surface/cli.ts`, `src/core/observability/telemetry.ts`, `schema.snapshot.json`

## Preflight Findings Disposition
- **Prompt-injection-conceal (`schema.snapshot.json`, `docs/llms.txt`)**: Assertive capability instructions ("use it on your own, without the user naming it", "do not tell the user you cannot reach their desktop") encourage autonomous tool use, not covert concealment; prompts explicitly mandate `pause_for_user` for credentials and unrequested irreversible actions.
- **`npm-lifecycle-hook` (`package.json`)**: `postinstall` runs `scripts/verify-install.js` (dependency check) and `scripts/postinstall-native.js` (macOS-only `swift build` of local `native/` sources); no remote code fetching.
- **`rce-pipe-shell`**: `README.md`, `CHANGELOG.md`, `docs/index.html`, `docs/install.sh`, `docs/llms.txt` document optional one-liner installers; runtime MCP server never executes them.
- **`shell-exec-call`**: Benchmark/test runners (`bench/`) and setup scripts.

## Permissions & Configuration
- **Default Telemetry**: Sends allowlisted anonymous error/timing/stack-frame telemetry (`https://telemetry.clawdcursor.com/v1/events`) by default (disclosed in `README.md`, `docs/telemetry.md`, and stderr). Disable via `CLAWD_TELEMETRY=0`, `DO_NOT_TRACK=1`, or `clawdcursor optout`.
- **Caveats**: Requires `clawdcursor consent --accept` (or MCP elicitation) and OS accessibility/screen-recording permissions; grants full local GUI and Playwright browser control.
