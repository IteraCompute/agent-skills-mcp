# Security & Quality Audit — Constraint-Driven Development

- **Upstream**: `addyosmani/agent-skills` (`skills/constraint-driven-development`)
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`35,640` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (MIT)
- **Inspected Files**: `SKILL.md`, `references/floor-guard.md`, `scripts/quality-gate.mjs`
- **Preflight Findings**: `1` medium (`shell-exec-call` at `references/floor-guard.md:21`, `import { execFileSync } from 'node:child_process';`). Verified as a documented Node.js reference script inside Markdown that invokes `git` with array arguments (`shell: false` default) to inspect diffs for weakened rules, suppressions, stubs, or deleted tests without printing matched secret values.
- **Permissions / Env Vars**: `quality-gate.mjs` only reads local Semgrep/axe JSON reports (`node:fs`). Adapted `floor-guard` script requires read-only `git` execution in a repository. Recommended CI tools (`gitleaks --redact`, `semgrep`, `osv-scanner`, `lighthouse`, `axe`) are optional project-level installs.
- **Caveats**: When adapting `floor-guard.md`, validate `--base` CLI input so leading dashes cannot be interpreted as `git` flags. No prompt injection or exfiltration found.
