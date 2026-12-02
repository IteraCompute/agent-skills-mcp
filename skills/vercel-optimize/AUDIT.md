# Security & Quality Audit — Vercel Optimize

- **Upstream**: `vercel-labs/agent-skills` (`skills/vercel-optimize`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `156` (`846,353` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 3`

## AI Security & Quality Review

### Security Audit — `vercel-optimize`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`)
- **Inspected Files:** `SKILL.md`, `metadata.json`, `lib/vercel.mjs`, `lib/verify-claim.mjs`, `lib/sanitizers/undeclared-dep.mjs`, `scripts/collect-signals.mjs`, `scripts/scan-codebase.mjs`, `scripts/deep-dive.mjs`.
- **Preflight Findings Disposition (3 medium `shell-exec-call`):**
  1. `lib/vercel.mjs:3`: Uses `promisify(execFile)` (never `exec` or `shell: true`) with explicit argv arrays to invoke the local `vercel` CLI entry (`--version`, `whoami`, `metrics`, `usage`, `contract`, `api`), and applies `redactSensitiveText()` to stderr/error output. Benign.
  2. `lib/verify-claim.mjs:4,996`: Uses `execFile` to invoke `rg` (ripgrep) with fixed glob filters for local cache-tag invalidation checks. Benign.
  3. `lib/sanitizers/undeclared-dep.mjs:10`: `'child_process'` appears solely as a string element in `NODE_BUILTINS` to avoid flagging Node built-ins as missing dependencies. False positive.
- **Permissions / Env Vars:** Requires Node.js 20+, authenticated `vercel` CLI v53+ (`vercel login`), linked project (`.vercel/` or `VERCEL_PROJECT_ID` + `VERCEL_ORG_ID`), and Observability Plus for route-level metrics.
- **Caveats:** Runs local static scanners and read-only Vercel CLI metric/billing queries; repo-level `license_spdx` is `NOASSERTION`.
