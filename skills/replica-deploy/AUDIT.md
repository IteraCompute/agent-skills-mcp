# Security & Quality Audit — Replica Deploy

- **Upstream**: `Jakeschincariol/replica-skill` (`replica-deploy`)
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`5,803` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **Inspected Files**: `SKILL.md`, `preflight.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Analysis**: `SKILL.md` and `preflight.md` provide a production readiness and launch checklist covering Playwright tests, parity checks, rebrand sweep, listing lint, separate production database, DNS/SPF/DKIM/DMARC, Stripe live mode, OAuth redirects, error/uptime monitoring, and mobile store submission. Explicitly requires explicit user approval before going live and forbids the agent from buying domains, entering cards, typing passwords, or pasting live keys.
- **Permissions / Env Vars**: No scripts bundled; documents user-managed production env vars (database, Stripe, OAuth, email) without storing or exfiltrating secrets.
- **Caveats**: Preflight commands reference sibling scripts (`../replica-diff/parity.py`, `../replica-brand/sweep.py`, `../replica-launch/listing.py`) via relative paths.
