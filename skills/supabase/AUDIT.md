# Security & Quality Audit — Supabase

- **Upstream**: `supabase/agent-skills` (`skills/supabase`)
- **Pinned Commit**: `c9be0e931b7930f7d02126d04774d904c381e7d7`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`24,432` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS` (`pinned_commit`: `c9be0e931b7930f7d02126d04774d904c381e7d7`)

**Inspected Files:** `SKILL.md`, `CHANGELOG.md`, `references/skill-feedback.md`, and `assets/feedback-issue-template.md` (4 files, 24,432 bytes, MIT).

**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. No prompt injection, secret exfiltration, or unsafe remote execution. `curl` example only performs an HTTP status-code health check against `https://mcp.supabase.com/mcp`. Feedback issue submission requires explicit user permission.

**Required Permissions / Env Vars / Caveats:** References `SUPABASE_ACCESS_TOKEN` (recommends scoped PATs over classic tokens) and `SUPABASE_DB_PASSWORD` for CLI/MCP operations, and advises fetching live Markdown docs from `supabase.com` before implementation. Strongly enforces RLS, `service_role` key protection, and safe migration practices.
