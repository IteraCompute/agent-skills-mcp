# Security & Quality Audit — Supabase Postgres Best Practices

- **Upstream**: `supabase/agent-skills` (`skills/supabase-postgres-best-practices`)
- **Pinned Commit**: `c9be0e931b7930f7d02126d04774d904c381e7d7`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `36` (`64,001` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS` (`pinned_commit`: `c9be0e931b7930f7d02126d04774d904c381e7d7`)

**Inspected Files:** `SKILL.md` and `references/security-rls-basics.md` plus directory review of all 36 Markdown reference files covering `query-*`, `conn-*`, `security-*`, `schema-*`, `lock-*`, `data-*`, `monitor-*`, and `advanced-*` rules (64,001 bytes, MIT).

**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Contains zero executable scripts and purely static SQL/Postgres best-practice guidance.

**Required Permissions / Env Vars / Caveats:** None; purely informational reference skill applicable to any PostgreSQL database. No external network calls or credentials required.
