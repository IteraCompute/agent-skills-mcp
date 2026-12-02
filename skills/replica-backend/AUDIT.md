# Security & Quality Audit — Replica Backend

- **Upstream**: `Jakeschincariol/replica-skill` (`replica-backend`)
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **License**: `MIT`
- **Category**: `backend-api-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`4,075` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51` (`Jakeschincariol/replica-skill`)
- **Inspected Files**: `SKILL.md` (90 lines, 4,075 bytes; no executable scripts or hooks).
- **Preflight Disposition**: 0 critical, 0 high, 0 medium, 0 info findings. No hidden instructions or exfiltration. Explicitly prohibits scraping/proxying original app private endpoints, forbids the agent from signing up or handling live keys/cards, and mandates `.env.example` without secret values plus a server security checklist.
- **Required Permissions / Env Vars**: Workspace read/write access; generated projects use user-managed `.env.local` keys (e.g., Supabase, Stripe test keys, Resend/Postmark, OAuth developer credentials) supplied solely by the user.
- **Caveats**: Expects `replica/architecture.md` from `/replica-architect`; reminds users that OAuth scopes like Google Calendar require provider verification before public launch.
