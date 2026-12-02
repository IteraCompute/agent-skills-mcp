# Security & Quality Audit — Deploy to Vercel

- **Upstream**: `vercel-labs/agent-skills` (`skills/deploy-to-vercel`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`9,951` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`, `skills/deploy-to-vercel`)
- **Inspected Files**: `SKILL.md` (full 230 lines, sole file in directory).
- **Preflight Disposition**: 0 findings (`critical: 0, high: 0, medium: 0, info: 0`).
- **Security Review**: No prompt injection or credential exfiltration. Explicitly requires user confirmation before `git push` and warns users not to share temporary deployment claim links. Inspects local `.vercel/project.json` or `.vercel/repo.json`, git remote, and `vercel whoami`/`vercel teams list`.
- **Required Permissions / Env**: Shell access for `git` and `vercel` CLI; Vercel authentication (via `vercel login`) or outbound network access to `*.vercel.com` and `registry.npmjs.org` for `--temporary` deploys.
- **Caveats**: (1) Repository-level `license_spdx` is `NOASSERTION` (`permissive_for_vendoring: false`) and `SKILL.md` omits a `license` field. (2) Instructs `npm install -g vercel` and unpinned `npx vercel@latest deploy [path] --temporary -y` as a no-auth fallback, and recommends escalated network permissions in sandboxed environments when network egress is blocked.
