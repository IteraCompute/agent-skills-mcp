# Security & Quality Audit — Vercel CLI with Tokens

- **Upstream**: `vercel-labs/agent-skills` (`skills/vercel-cli-with-tokens`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`10,829` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit — `vercel-cli-with-tokens`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`)
- **Inspected Files:** `SKILL.md` (full 353 lines; single-file skill, no bundled scripts).
- **Preflight Findings:** None (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- **Security & Quality Review:** Instructs agents to authenticate the `vercel` CLI via `VERCEL_TOKEN`, `VERCEL_PROJECT_ID`, and `VERCEL_ORG_ID` environment variables (explicitly forbidding passing `--token` on the CLI to prevent shell history leakage). Defaults to preview deployments and explicitly requires user approval before `git push` or paid Stripe Projects plan changes.
- **Permissions / Env Vars:** Requires `VERCEL_TOKEN` (from env or local `.env`), optional `VERCEL_PROJECT_ID` / `VERCEL_ORG_ID`, and `vercel` / `git` / `stripe` CLI execution.
- **Caveats:** Reads `.env` for Vercel token discovery and runs non-interactive `-y` CLI commands (`vercel deploy`, `vercel env`, `vercel domains`); operators should scope `VERCEL_TOKEN` appropriately and note repo-level `license_spdx: NOASSERTION`.
