# Security & Quality Audit — CI/CD and Automation

- **Upstream**: `addyosmani/agent-skills` (`skills/ci-cd-and-automation`)
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`11,677` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (MIT)
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: None (`0` critical/high/medium/info).
- **Permissions / Env Vars**: None directly required by the skill (pure documentation). Example GitHub Actions workflows reference standard placeholder secrets (`CI_DB_PASSWORD`, `VERCEL_TOKEN`) via `${{ secrets.* }}` and environment variables to avoid shell injection.
- **Caveats**: Cross-references `debugging-and-error-recovery` by name. No unpinned curl-pipe-sh patterns, hardcoded secrets, or prompt injection found.
