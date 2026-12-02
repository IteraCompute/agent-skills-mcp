# Security & Quality Audit — MobileBuildMCP

- **Upstream**: `getsentry/MobileBuildMCP` (`.`)
- **Pinned Commit**: `2998ac77ebbca59544e88a27f34bfb830db9d924`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1837` (`8,302,632` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 47`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `2998ac77ebbca59544e88a27f34bfb830db9d924` (`mobilebuildmcp@2.7.1`)

### Inspected Files
- `package.json`, `server.json`, `README.md`
- `scripts/install-git-hooks.js`
- `src/cli.ts`, `src/server/start-mcp-server.ts`, `src/cli/commands/upgrade.ts`, `src/utils/sentry.ts`

### Preflight Findings Disposition
- **High (`npm-lifecycle-hook` x1):** `package.json` defines `"prepare": "node scripts/install-git-hooks.js"`. Inspected `scripts/install-git-hooks.js`: it checks `git rev-parse --is-inside-work-tree` and sets `core.hooksPath .githooks`, cleanly exiting `0` when installed via npm outside a git repo.
- **High (`sensitive-credential-path` x2):** `example_projects/*/.gitignore` only ignore `.netrc`.
- **Medium (`shell-exec-call` x47):** Subprocess calls in `src/integrations/xcode-tools-bridge/`, `src/cli/daemon-control.ts`, `src/cli/commands/upgrade.ts`, `src/benchmarks/`, `scripts/`, and tests are legitimate for invoking `xcodebuild`/`xcrun`/simulator tools and optional explicit upgrades.

### Permissions, Env Vars & Caveats
- Requires macOS 14.5+, Xcode 16.x+, and Node.js 18+.
- Sends internal error and lifecycle telemetry to Sentry (`sendDefaultPii: false`, home paths redacted) unless disabled via `MOBILEBUILDMCP_SENTRY_DISABLED=true`.
- Optional env vars: `MOBILEBUILDMCP_SENTRY_DISABLED`, `MOBILEBUILDMCP_ENABLED_WORKFLOWS`, `INCREMENTAL_BUILDS_ENABLED`, `MOBILEBUILDMCP_DEBUG`.
