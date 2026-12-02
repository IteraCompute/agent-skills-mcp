# Security & Quality Audit — Writing Guidelines

- **Upstream**: `vercel-labs/agent-skills` (`skills/writing-guidelines`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`1,272` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit — `writing-guidelines`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`)
- **Inspected Files:** `SKILL.md` (all 39 lines; single-file skill).
- **Preflight Findings:** None (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- **Security & Quality Review:** Contains no prompt injection, shell execution, or secret access. However, unlike `web-design-guidelines`, this skill bundles no local rules and instructs the agent to fetch `https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md` via `WebFetch` before each review and follow the fetched rules/format instructions.
- **Permissions / Env Vars:** Requires `WebFetch` outbound HTTPS access to `raw.githubusercontent.com` and read access to target docs/prose files; no env vars required.
- **Caveats:** Unpinned `main` branch dependency introduces remote instruction drift/supply-chain trust on upstream `vercel-labs/writing-guidelines` and fails offline; pinning a local snapshot with SHA-256 (as in `web-design-guidelines`) is recommended. Repo `license_spdx` is `NOASSERTION`.
