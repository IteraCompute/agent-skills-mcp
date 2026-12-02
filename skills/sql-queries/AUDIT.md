# Security & Quality Audit — SQL Queries

- **Upstream**: `phuryn/pm-skills` (`pm-data-analytics/skills/sql-queries`)
- **Pinned Commit**: `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`3,715` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`  
**Inspected Files:** `SKILL.md` (3,715 bytes, single-file skill)

### Security & Quality Review
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content Inspection:** Pure Markdown prompt instructions guiding SQL query generation across BigQuery, PostgreSQL, MySQL, Snowflake, and SQL Server, schema analysis, indexing/partitioning notes, and sample test queries. No executable scripts, install hooks, credential access, or prompt injection detected.
- **Permissions / Env Vars:** None required (optional local file reading for user-supplied schema files).
- **Caveats:** External links in *Further Reading* point to `productcompass.pm` articles only.
